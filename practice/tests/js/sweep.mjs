// Every problem in Java and C++, on the built site's compilers (what the browser runs):
//   solution   the reference solution builds without a warning and passes every test, hidden ones
//              included, at the page's time limits
//   starter    the starter code builds without a warning at every level and runs every test to the
//              end, and the scratch starter builds and runs
// That's over 200 builds a language, so they're shared out over a pool of worker threads
// (sweep-worker.mjs). sweep-java.test.mjs and sweep-cpp.test.mjs run all of it;
// tools/check_solutions.mjs runs the solutions you name.
import assert from "node:assert/strict";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { availableParallelism } from "node:os";
import { join, resolve } from "node:path";
import { after, before, describe, test } from "node:test";
import { Worker } from "node:worker_threads";

import { REPO, data, importSite, readSiteJson, relaxLimits } from "./harness.mjs";

const TRACKS = [["algo", "algorithms", /^a\d+_/], ["coding", "reference", /^p\d+_/]];
const TOO_SLOW = /^Too slow/;
// What an unwritten method does: C++ stubs return empty values, so they are only wrong answers.
const STARTER_ERROR = { java: /UnsupportedOperationException/ };

/** Every problem: [{id, track, path of its solution (which may not exist)}]. */
export function problems(language, content = REPO) {
  return TRACKS.flatMap(([track, folder, pattern]) => readdirSync(join(resolve(content), folder))
    .filter((id) => pattern.test(id))
    .map((id) => ({ id, track, path: join(resolve(content), folder, id, `solution.${language}`) })));
}

// Errors anywhere in a build, and warnings in the file the solver writes.
const complaints = (build, file) => build.diagnostics
  .filter((d) => d.severity === "error" || d.file === file)
  .map((d) => `${d.severity} ${d.file}:${d.line}: ${d.message}`);
const crashes = (messages) => messages.filter((m) => m.type === "fatal").map((m) => `stopped: ${m.message}`);

// Each check returns what's wrong: [] when all is well. `tc` is harness.mjs's toolchain().
const CHECKS = {
  async solution(tc, language, { id, track, path }) {
    if (!existsSync(path)) return [`no solution.${language}`];
    const { scaleLimits } = await importSite("compiled.js");
    const file = await readSiteJson(`tests/${track}/${id}.json`);
    const tests = relaxLimits(scaleLimits(file.tests, language));
    let wrong = [];
    // The limits are short and this machine may be busy: a right answer that was too slow gets
    // two more tries, as in tools/build_algo.py.
    for (let attempt = 0; attempt < 3; attempt++) {
      // Every level's tests, on the last level's harness, as a finished session submits them.
      const { build, ends } = await tc.tests(file, readFileSync(path, "utf8"), tests, track === "coding" ? data.levels.at(-1) : null);
      wrong = complaints(build, file.langs[language].file);
      if (!build.ok) return wrong;
      const failed = ends.filter((e) => !e.passed);
      wrong.push(...failed.map((e) => `${e.id}: ${e.error ?? JSON.stringify(e.steps.find((s) => !s.ok))}`));
      if (ends.length !== tests.length) wrong.push(`${ends.length} of ${tests.length} tests ran`);
      if (!failed.length || !failed.every((e) => TOO_SLOW.test(e.error ?? ""))) break;
    }
    return wrong;
  },

  async starter(tc, language, { id, track }) {
    const file = await readSiteJson(`tests/${track}/${id}.json`);
    const lang = (track === "algo" ? data.algo.problems : data.problems).find((p) => p.problem.id === id).langs[language];
    const wrong = [];
    let code = lang.starter_code;
    for (const level of track === "coding" ? data.levels : [null]) {
      // A later level's stubs go in at the end of the class, as "Insert at cursor" would.
      if (level > 1) {
        const close = code.lastIndexOf("}");
        code = `${code.slice(0, close).replace(/\s*$/, "\n")}\n${lang.stubs[String(level)]}${code.slice(close)}`;
      }
      const tests = level === null ? file.tests : file.tests.filter((t) => t.level <= level);
      const { build, ends, messages } = await tc.tests(file, code, tests, level);
      const found = [...complaints(build, lang.file), ...crashes(messages)];
      if (build.ok && ends.length !== tests.length) found.push(`${ends.length} of ${tests.length} tests ran`);
      if (build.ok && level && STARTER_ERROR[language] && !STARTER_ERROR[language].test(ends[0]?.error ?? "")) found.push(`the first test said: ${ends[0]?.error}`);
      wrong.push(...found.map((text) => (level ? `level ${level}: ${text}` : text)));
    }
    const scratch = await tc.scratch(file, lang.starter_code, lang.scratch_starter);
    wrong.push(...[...complaints(scratch.build, lang.file), ...crashes(scratch.messages)].map((text) => `scratch: ${text}`));
    return wrong;
  },
};
export const check = (kind, ...args) => CHECKS[kind](...args);

/** Half the machine: other test files run at the same time. */
export const workers = () => Math.max(1, Math.min(8, Math.floor(availableParallelism() / 2)));

/** Worker threads with a toolchain each. run(kind, item) resolves with what's wrong. */
export function pool(language, size = workers()) {
  const waiting = []; // jobs no worker has taken yet
  const idle = [];
  const all = Array.from({ length: size }, () => {
    const worker = new Worker(new URL("./sweep-worker.mjs", import.meta.url), { workerData: { language } });
    worker.job = null;
    worker.on("message", ({ wrong, error }) => {
      const { ok, no } = worker.job;
      worker.job = null;
      if (error) no(new Error(error)); else ok(wrong);
      idle.push(worker);
      next();
    });
    worker.on("error", (err) => { worker.job?.no(err); worker.job = null; });
    idle.push(worker);
    return worker;
  });
  function next() {
    while (waiting.length && idle.length) {
      const worker = idle.pop();
      worker.job = waiting.shift();
      worker.postMessage({ kind: worker.job.kind, item: worker.job.item });
    }
  }
  return {
    run: (kind, item) => new Promise((ok, no) => { waiting.push({ kind, item, ok, no }); next(); }),
    close: () => Promise.all(all.map((w) => w.terminate())),
  };
}

export function sweep(language) {
  describe(`${language}: every problem's solution and starter code`, { concurrency: true }, () => {
    let toolchains;
    before(() => { toolchains = pool(language); });
    after(() => toolchains.close());
    for (const kind of Object.keys(CHECKS)) {
      for (const item of problems(language)) {
        test(`${item.id}: ${kind}`, async () => { assert.deepEqual(await toolchains.run(kind, item), []); });
      }
    }
  });
}
