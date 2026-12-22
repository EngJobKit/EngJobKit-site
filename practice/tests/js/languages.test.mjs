// Java and C++ on the built site's javac and clang: every problem has a reference solution in both,
// and the standard library and language features interview code uses work (apis/Scratch.java and
// apis/scratch.cpp, run as scratch files that check themselves), as do the gaps the README names,
// so it stays true.
//
// sweep-java.test.mjs and sweep-cpp.test.mjs run every problem's solution and starter code;
// java.test.mjs and cpp.test.mjs check crashes, compile errors and time limits.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { before, describe, test } from "node:test";

import { data, readSiteJson, toolchain } from "./harness.mjs";

const LANGUAGES = ["java", "cpp"];

test("every problem has a reference solution in every language", () => {
  const missing = [...data.problems, ...data.algo.problems]
    .flatMap((p) => LANGUAGES.filter((language) => !p.references[language]).map((language) => `${p.problem.id}: ${language}`));
  assert.deepEqual(missing, []);
});

// -- the standard library ------------------------------------------------------------------
const SCRATCH = { java: "Scratch.java", cpp: "scratch.cpp" };
// Gaps the README names, and the compiler's message for each.
const GAPS = {
  java: [["java.util.StringJoiner", 'String s = new java.util.StringJoiner(",").toString();', /cannot find symbol/]],
  cpp: [["exceptions", 'throw std::runtime_error("x");', /cannot use 'throw' with exceptions disabled/]],
};
const program = (language, body) => (language === "java"
  ? `public class Scratch {\n    public static void main(String[] args) {\n        ${body}\n    }\n}\n`
  : `#include <bits/stdc++.h>\nint main() {\n    ${body}\n}\n`);

for (const language of LANGUAGES) {
  describe(`${language}: the standard library`, () => {
    let tc;
    let file;
    let starter;
    before(async () => {
      tc = await toolchain(language);
      const twoSum = data.algo.problems.find((p) => p.problem.id.endsWith("two_sum"));
      file = await readSiteJson(`tests/algo/${twoSum.problem.id}.json`);
      starter = twoSum.langs[language].starter_code;
    });

    test("what interview code uses works", async () => {
      const code = readFileSync(new URL(`./apis/${SCRATCH[language]}`, import.meta.url), "utf8");
      const { build, out, exitCode } = await tc.scratch(file, starter, code);
      assert.ok(build.ok, JSON.stringify(build.diagnostics.filter((d) => d.severity === "error")));
      const lines = out.trimEnd().split("\n");
      assert.deepEqual(lines.filter((l) => l.startsWith("FAIL")), []);
      const ok = lines.filter((l) => l.startsWith("ok ")).length;
      assert.ok(ok > 40, `only ${ok} checks ran`);
      assert.equal(lines.at(-1), `${ok} passed, 0 failed`);
      assert.ok(lines.includes("printf 1 two"), "printf and the stream print in order");
      assert.equal(exitCode, 0);
    });

    for (const [name, body, message] of GAPS[language]) {
      test(`${name} doesn't compile, as the README says`, async () => {
        const build = await tc.compile({
          files: { ...file.langs[language].files, [file.langs[language].file]: starter, [SCRATCH[language]]: program(language, body) },
          main: language === "java" ? "Scratch" : SCRATCH[language],
          mode: "check",
        });
        assert.equal(build.ok, false);
        assert.match(build.diagnostics.map((d) => d.message).join("\n"), message);
      });
    }
  });
}
