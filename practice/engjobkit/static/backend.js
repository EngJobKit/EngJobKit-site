// The app's backend, in the browser. There is no server: every api() call (common.js) lands in
// handle() below, and the answers have the shapes the pages expect.
//
//   sessions, timers, scoring    kept in localStorage (one key, every track), with your stories
//                                and interview plans
//   questions and study pages    data.json (the index) and data/ (each item), built by
//                                tools/build_static.py
//   each problem's tests         tests/coding/<id>.json and tests/algo/<id>.json
//   Run, Submit, Run scratch     Python in a Web Worker (python.js); Java and C++ compiled and
//                                run in Web Workers (compiled.js)
//   lint and Format              ruff compiled to WebAssembly (lint.js); for Java and C++, the
//                                compiler's warnings (no Format)
//
// createBackend() takes those as dependencies so tests/js/ can drive it with fakes.
import { cpp, java } from "./compiled.js";
import * as python from "./python.js";
import * as ruff from "./lint.js";
import { slugOf } from "./routes.js";

const STORAGE_KEY = "engjobkit-static-v1"; // "static" predates the in-browser runner
const BACKUP_FORMAT = "engjobkit-history";

export class ApiError extends Error {
  constructor(message, status = 409) {
    super(message);
    this.status = status;
  }
}

function browserDeps() {
  const url = (path) => new URL(path, import.meta.url); // pages sit in folders of their own
  return {
    fetchJson: async (path) => {
      const res = await fetch(url(path));
      if (!res.ok) throw new ApiError(`Could not load ${path} (${res.status})`, 500);
      return res.json();
    },
    fetchText: async (path) => {
      const res = await fetch(url(path));
      if (!res.ok) throw new ApiError(`Could not load ${path} (${res.status})`, 500);
      return res.text();
    },
    storage: {
      get: () => localStorage.getItem(STORAGE_KEY),
      set: (text) => localStorage.setItem(STORAGE_KEY, text),
    },
    python,
    java,
    cpp,
    ruff,
    clock: () => Date.now() / 1000,
    random: Math.random,
    onStorageError: (message) => window.dispatchEvent(new CustomEvent("swe-storage", { detail: message })),
  };
}

export function createBackend(deps) {
  const { fetchJson, fetchText, storage, clock, random } = deps;

  // ---------------------------------------------------------------- data
  // data.json is the index: what the lists, the home page and the history show. Everything else
  // about an item (its statement, starter code, hints, solutions, a study page's text) is in a
  // file of its own, data/<track>/<id>.json, fetched the first time a request needs it.
  let bundle = null; // data.json, with each item's details merged in once they're loaded
  let bundleLoad = null;
  const details = new Map(); // "<track>/<id>" -> the load
  const testFiles = new Map(); // "coding/<id>" -> the problem's tests file

  async function loadBundle() {
    bundleLoad ??= fetchJson("data.json").then((data) => { bundle = data; });
    await bundleLoad;
  }

  function ensure([track, id]) {
    const key = `${track}/${id}`;
    if (!details.has(key)) {
      const load = fetchJson(`data/${key}.json`).then((more) => { Object.assign(holder(track, id), more); });
      details.set(key, load);
      load.catch(() => details.delete(key)); // offline, say: the next request tries again
    }
    return details.get(key);
  }

  // The index entry an item's details go into.
  function holder(track, id) {
    if (track === "coding") return problemData(id);
    if (track === "algo") return algoData(id);
    if (track === "design") return id === "framework" ? bundle.design : designData(id);
    if (track === "behavioral") return bundle.behavioral;
    const [, page, files] = id.match(/^(.*?)(\.files)?$/); // learn-<track>/<page>[.files]
    const found = foundations(track.slice("learn-".length));
    const kind = files ? "projects" : "pages";
    found[kind] ??= {};
    return (found[kind][page] ??= {});
  }

  // Ids can also be given as they are in the addresses: "coin-change" for "a05_coin_change".
  const isItem = (id, wanted) => id === wanted || slugOf(id) === wanted;

  // Every test of a problem, shown and hidden: fetched the first time it runs.
  async function testsFile(track, id) {
    const key = `${track}/${id}`;
    if (!testFiles.has(key)) {
      const load = fetchJson(`tests/${key}.json`);
      testFiles.set(key, load);
      load.catch(() => testFiles.delete(key));
    }
    return testFiles.get(key);
  }

  let helpersText = null; // helpers.py for algorithm scratch runs
  const helpers = async () => (helpersText ??= await fetchText("py/helpers.py"));

  function problemData(problemId) {
    const found = bundle.problems.find((p) => isItem(p.problem.id, problemId));
    if (!found) throw new ApiError(`Unknown problem '${problemId}'`, 404);
    return found;
  }

  // ---------------------------------------------------------------- storage
  let state = { nextId: 1, sessions: [] };
  let storageWarned = false;

  // Re-read on every request so two open tabs don't overwrite each other. If storage is
  // unavailable (some private modes), the in-memory copy carries on for this page load.
  function readState() {
    try {
      const raw = storage.get();
      if (raw) state = JSON.parse(raw);
    } catch { /* keep the in-memory state */ }
  }

  function persist() {
    try {
      storage.set(JSON.stringify(state));
    } catch (err) {
      if (!storageWarned) {
        storageWarned = true;
        deps.onStorageError?.(`Your work isn't being saved: this browser refused to store it (${err.message}). Export your history from the History page to keep it.`);
      }
    }
  }

  function getSession(id) {
    const s = state.sessions.find((x) => x.id === id);
    if (!s) throw new ApiError("Session not found.", 404);
    return s;
  }

  const activeSession = () => [...state.sessions].reverse().find((s) => s.status === "active") ?? null;

  // ---------------------------------------------------------------- timer (all three tracks)
  // Elapsed time is wall clock minus recorded pauses, so reloading or closing the tab changes
  // nothing: a strict session's clock keeps running.
  function elapsed(s, now = clock()) {
    if (s.status === "finished") return s.final_elapsed;
    const end = s.paused_at !== null ? s.paused_at : now;
    return Math.max(0, end - s.started_at - s.total_paused);
  }

  function timerState(s) {
    const spent = elapsed(s);
    return {
      elapsed: spent,
      limit: s.time_limit,
      remaining: Math.max(0, s.time_limit - spent),
      overtime: spent >= s.time_limit,
      paused: s.paused_at !== null,
      status: s.status,
      mode: s.mode,
    };
  }

  function requireEditable(s) {
    if (s.status !== "active") throw new ApiError("This session has ended.");
    if (s.paused_at !== null) throw new ApiError("The session is paused. Resume to continue.");
  }

  function saveCode(s, body) {
    requireEditable(s);
    if (body?.code != null) s.code = body.code;
    if (body?.scratch != null) s.scratch = body.scratch;
  }

  function pause(s) {
    if (s.mode !== "pausable") throw new ApiError("This is a strict session: the timer cannot be paused.");
    requireEditable(s);
    const now = clock();
    if (elapsed(s, now) >= s.time_limit) {
      throw new ApiError("Time is up; overtime is untimed, so there is nothing to pause.");
    }
    s.pauses.push({ started_at: now, ended_at: null, start_elapsed: elapsed(s, now) });
    s.paused_at = now;
  }

  function resume(s) {
    if (s.status !== "active") throw new ApiError("This session has ended.");
    if (s.paused_at === null) throw new ApiError("The session is not paused.");
    const now = clock();
    s.total_paused += now - s.paused_at;
    s.paused_at = null;
    for (const p of s.pauses) if (p.ended_at === null) p.ended_at = now;
  }

  function finish(s) {
    if (s.status !== "active") throw new ApiError("This session has already ended.");
    if (s.paused_at !== null) resume(s);
    const now = clock();
    s.final_elapsed = elapsed(s, now);
    s.finished_at = now;
    s.status = "finished";
  }

  // Count and total length of pauses; one still open counts up to now.
  function pauseSummary(pauses) {
    const now = clock();
    return {
      count: pauses.length,
      total_seconds: pauses.reduce((sum, p) => sum + (p.ended_at ?? now) - p.started_at, 0),
    };
  }

  const pick = (pool) => pool[Math.floor(random() * pool.length)];
  // A random item's id: one you haven't tried, if there is one and you prefer it.
  function pickUnseen(pool, idOf, tried, preferUnseen) {
    const seen = new Set(tried);
    const unseen = preferUnseen ? pool.filter((x) => !seen.has(idOf(x))) : [];
    return idOf(pick(unseen.length ? unseen : pool));
  }

  // ---------------------------------------------------------------- the AI interviewer (every track)
  const PERSONAS = ["strict", "helpful", "probing"];
  const HINT_SOURCES = ["api", "pasted", "built-in"];
  const askedOf = (s) => s.asked ?? [];

  // Log one answer from the interviewer, at the current time. Accepted while paused too, so a
  // reply that arrives after a pause isn't lost; the page doesn't ask while paused.
  function logHint(s, body) {
    if (s.status !== "active") throw new ApiError("This session has ended.");
    const profile = body?.profile;
    const question = body?.question ?? "";
    const answer = body?.answer;
    const source = body?.source ?? "api";
    if (!PERSONAS.includes(profile)) throw new ApiError(`profile must be one of: ${PERSONAS.join(", ")}.`, 400);
    if (!HINT_SOURCES.includes(source)) throw new ApiError(`source must be one of: ${HINT_SOURCES.join(", ")}.`, 400);
    if (typeof question !== "string" || question.length > 2000) throw new ApiError("question must be text, up to 2,000 characters.", 400);
    if (typeof answer !== "string" || !answer.trim() || answer.length > 4000) {
      throw new ApiError("answer must be text, 1 to 4,000 characters.", 400);
    }
    const hint = { at: elapsed(s), profile, question: question.trim(), answer: answer.trim(), source };
    s.asked = [...askedOf(s), hint];
    return { hint, asked: s.asked };
  }

  // The interviewer's written review of a finished session (interviewer.js reads it out of the
  // AI's reply). One per session: a new one replaces it.
  const clip = (text, max) => String(text ?? "").trim().slice(0, max);
  function saveFeedback(s, body) {
    if (s.status !== "finished") throw new ApiError("The interviewer's review opens when the session ends.");
    const r = body?.review;
    if (!r || typeof r !== "object" || !clip(r.summary, 10)) throw new ApiError("That reply has no review in it.", 400);
    const texts = (list, n) => (Array.isArray(list) ? list : []).map((x) => clip(x, 1000)).filter(Boolean).slice(0, n);
    s.feedback = {
      at: clock(),
      source: body.source === "pasted" ? "pasted" : "api",
      model: clip(body.model, 100) || null,
      review: {
        verdict: clip(r.verdict, 60),
        summary: clip(r.summary, 2000),
        scores: (Array.isArray(r.scores) ? r.scores : []).slice(0, 8).map((x) => ({
          name: clip(x?.name, 60), score: Math.min(4, Math.max(1, Math.round(Number(x?.score)) || 1)), why: clip(x?.why, 600),
        })).filter((x) => x.name),
        points: (Array.isArray(r.points) ? r.points : []).slice(0, 40).map((x) => ({
          point: clip(x?.point, 400), covered: ["yes", "partly", "no"].includes(x?.covered) ? x.covered : "no", evidence: clip(x?.evidence, 600),
        })).filter((x) => x.point),
        strengths: texts(r.strengths, 5),
        improve: texts(r.improve, 5),
        follow_up: clip(r.follow_up, 600),
      },
    };
    return { feedback: s.feedback };
  }

  // ---------------------------------------------------------------- running code
  const lintSettings = (track) => bundle.ruff[track];

  async function lintCode(code, track) {
    try {
      return await deps.ruff.lint(code, lintSettings(track));
    } catch (err) {
      return { issues: [], error: `Lint is unavailable: ${err.message}` };
    }
  }

  const tooSlow = (result) => Boolean(result && !result.passed && (result.error ?? "").startsWith("Too slow"));

  // ---------------------------------------------------------------- languages
  // A coding or algorithms session is in one language, picked when it starts. The problems are
  // written in Python; data.json and the tests files carry each one's Java and C++ files too
  // (engjobkit/langs.py). Sessions from before there was a choice are Python.
  const LANGUAGES = ["python", "java", "cpp"];
  const OTHER_FILES = {
    python: { scratch: "scratch.py", tests: "tests.py" },
    java: { scratch: "Scratch.java", tests: "Tests.java" },
    cpp: { scratch: "scratch.cpp", tests: "tests.cpp" },
  };
  const languageOf = (s) => s.language ?? "python";

  function checkLanguage(language) {
    if (!LANGUAGES.includes(language)) {
      throw new ApiError(`Language must be one of: ${LANGUAGES.join(", ")}.`, 400);
    }
    return language;
  }

  // A problem's starter code, stubs and tests views in `language`: data.json's entry for Python.
  const inLanguage = (data, language) => (language === "python" ? data : data.langs[language]);

  // The reference solution in each language that has one: {python, java, cpp}.
  const references = (data) => ({ python: data.reference_code ?? null, ...data.references });

  // The names of the session's files: solution, scratch and (coding) the read-only tests.
  function fileNames(data, language) {
    const solution = language === "python" ? "solution.py" : data.langs[language].file;
    return { solution, ...OTHER_FILES[language] };
  }

  // Run `tests` against the solution. Python's lint is ruff's; a compiled language's is its
  // compiler's warnings, from the build the run did. `level`: a coding session's current level,
  // whose methods the harness calls.
  async function runTestsIn(language, { code, file, tests, track, level }) {
    if (language === "python") {
      const job = { code, className: file.class_name, tests, ...(file.options && { options: file.options }) };
      const run = await deps.python.runTests(job);
      return { run, lint: await lintCode(code, track) };
    }
    const lang = file.langs[language];
    const harness = track === "coding" ? lang.harness[String(level)] : lang.harness;
    const run = await deps[language].runTests({ code, tests, options: file.options, lang: { ...lang, harness } });
    return { run, lint: run.lint };
  }

  async function runScratchIn(language, { code, scratch, track, problemId }) {
    if (language === "python") {
      return track === "algo"
        ? deps.python.runScratch({ code, scratch, files: { "helpers.py": await helpers() } })
        : deps.python.runScratch({ code, scratch });
    }
    const file = await testsFile(track, problemId);
    return deps[language].runScratch({ code, scratch, lang: file.langs[language] });
  }

  async function lintIn(language, { code, track, problemId }) {
    if (language === "python") return lintCode(code, track);
    try {
      const file = await testsFile(track, problemId);
      return await deps[language].lint({ code, lang: file.langs[language] });
    } catch (err) {
      return { issues: [], error: `Lint is unavailable: ${err.message}` };
    }
  }

  // ---------------------------------------------------------------- coding results
  // Pass counts for one level's own tests from the last submit (optionally before a time).
  function levelRatio(subs, level, before) {
    for (const sub of [...subs].reverse()) {
      if (sub.kind !== "submit" || sub.level !== level) continue;
      if (before != null && sub.elapsed > before) continue;
      const counts = sub.breakdown[String(level)];
      if (counts) {
        return {
          passed: counts.shown_passed + counts.hidden_passed,
          total: counts.shown_total + counts.hidden_total,
          shown_passed: counts.shown_passed,
          shown_total: counts.shown_total,
          hidden_passed: counts.hidden_passed,
          hidden_total: counts.hidden_total,
        };
      }
    }
    return null;
  }

  // Score summary: the timed result (at the limit) and the final one (including overtime).
  function results(s) {
    const limit = s.time_limit;
    const subs = s.submissions ?? [];
    const times = Object.values(s.completions);
    const timedLevels = times.filter((t) => t <= limit).length;
    const finalLevels = times.length;
    const total = bundle.levels.length;
    let previous = 0;
    const levels = bundle.levels.map((level) => {
      const t = s.completions[level] ?? null;
      const row = {
        level,
        completed_at: t,
        split: t === null ? null : t - previous,
        target: bundle.pacing[level],
        delta: t === null ? null : t - bundle.pacing[level],
        overtime: t !== null && t > limit,
      };
      if (t !== null) previous = t;
      return row;
    });
    const timedStop = timedLevels < total ? timedLevels + 1 : null;
    const finalStop = finalLevels < total ? finalLevels + 1 : null;
    const spent = elapsed(s);
    return {
      time_limit: limit,
      elapsed: spent,
      overtime_seconds: Math.max(0, spent - limit),
      timed: {
        levels_completed: timedLevels,
        stopped_level: timedStop,
        stopped_level_ratio: timedStop ? levelRatio(subs, timedStop, limit) : null,
      },
      final: {
        levels_completed: finalLevels,
        stopped_level: finalStop,
        stopped_level_ratio: finalStop ? levelRatio(subs, finalStop, null) : null,
      },
      levels,
      pauses: pauseSummary(s.pauses),
      runs: subs.filter((x) => x.kind === "run").length,
      submits: subs.filter((x) => x.kind === "submit").length,
    };
  }

  // Full detail for the shown tests; counts per level for the hidden ones.
  function summarizeCoding(tests, run) {
    const shown = [];
    const breakdown = {};
    let allPassed = run.import_error === null && run.crashed === null;
    for (const test of tests) {
      const result = run.results[test.id] ?? null;
      const passed = Boolean(result?.passed);
      allPassed &&= passed;
      const counts = (breakdown[String(test.level)] ??= { shown_passed: 0, shown_total: 0, hidden_passed: 0, hidden_total: 0 });
      counts[`${test.visibility}_total`] += 1;
      counts[`${test.visibility}_passed`] += passed ? 1 : 0;
      if (test.visibility === "shown") {
        shown.push({
          id: test.id,
          level: test.level,
          name: test.name,
          passed,
          ran: result !== null,
          steps: result?.steps ?? [],
          total_steps: test.steps.length,
          failed_step: result?.failed_step ?? null,
          error: result?.error ?? null,
          stdout: result?.stdout ?? "",
          ms: result?.ms ?? null,
        });
      }
    }
    return { shown, breakdown, allPassed };
  }

  // ---------------------------------------------------------------- coding endpoints
  function sessionPayload(s) {
    const data = problemData(s.problem_id);
    const unlocked = Math.min(s.current_level, bundle.levels.length);
    const language = languageOf(s);
    const view = inLanguage(data, language);
    return {
      id: s.id,
      problem: data.problem,
      mode: s.mode,
      status: s.status,
      language,
      files: fileNames(data, language),
      current_level: s.current_level,
      all_levels_done: s.current_level > bundle.levels.length,
      levels: data.levels.slice(0, unlocked).map((lv) => ({
        ...lv,
        stubs: language === "python" ? lv.stubs : view.stubs[String(lv.level)],
        completed_at: s.completions[lv.level] ?? null,
      })),
      code: s.code,
      scratch: s.scratch,
      tests_source: view.tests_source[String(unlocked)],
      timer: timerState(s),
      pacing: bundle.pacing,
      conventions_html: bundle.conventions_html,
      asked: askedOf(s),
    };
  }

  function levelSummaries(data) {
    return data.levels.map(({ level, title, statement_html }) => ({ level, title, statement_html }));
  }

  const endpoints = {
    listProblems() {
      const attempts = {};
      const best = {};
      for (const s of state.sessions) {
        attempts[s.problem_id] = (attempts[s.problem_id] ?? 0) + 1;
        if (s.status === "finished") {
          best[s.problem_id] = Math.max(best[s.problem_id] ?? 0, results(s).timed.levels_completed);
        }
      }
      return {
        problems: bundle.problems.map(({ problem }) => ({
          ...problem,
          attempts: attempts[problem.id] ?? 0,
          best_timed_levels: best[problem.id] ?? null,
        })),
        time_limit: bundle.time_limit,
        pacing: bundle.pacing,
      };
    },

    // The full question, design hints or reference solution, outside any session. Refused while
    // a session on this problem is running, so a live timed attempt can't peek.
    study(problemId, kind) {
      if (!["question", "hints", "reference"].includes(kind)) {
        throw new ApiError(`Unknown view '${kind}'`, 404);
      }
      const data = problemData(problemId);
      const live = activeSession();
      if (live && live.problem_id === data.problem.id) {
        throw new ApiError("This problem is in a running session. End the session to open it.");
      }
      const out = { problem: data.problem, kind };
      if (kind === "question") {
        out.conventions_html = bundle.conventions_html;
        out.levels = levelSummaries(data);
      } else if (kind === "hints") {
        out.hints_html = data.hints_html;
      } else {
        out.analysis_html = data.analysis_html;
        out.references = references(data);
      }
      return out;
    },

    active() {
      const s = activeSession();
      if (!s) return { session: null };
      return {
        session: {
          id: s.id,
          problem: problemData(s.problem_id).problem,
          mode: s.mode,
          current_level: s.current_level,
          timer: timerState(s),
        },
      };
    },

    // A random problem's id, for a start that names none.
    choose({ prefer_unseen: preferUnseen = true } = {}) {
      if (!bundle.problems.length) throw new ApiError("No problems are built. Run tools/build_problem.py --all.", 500);
      return pickUnseen(bundle.problems, (p) => p.problem.id, state.sessions.map((s) => s.problem_id), preferUnseen);
    },

    start({ problem_id: problemId, mode, language = "python" }) {
      if (!["strict", "pausable"].includes(mode)) throw new ApiError("Mode must be 'strict' or 'pausable'.", 400);
      checkLanguage(language);
      const data = problemData(problemId);
      if (activeSession()) throw new ApiError("Finish or end your active session before starting another.");
      const s = {
        id: state.nextId++,
        problem_id: data.problem.id,
        mode,
        status: "active",
        started_at: clock(),
        time_limit: bundle.time_limit,
        paused_at: null,
        total_paused: 0,
        current_level: 1,
        language,
        code: inLanguage(data, language).starter_code,
        scratch: inLanguage(data, language).scratch_starter,
        finished_at: null,
        final_elapsed: null,
        completions: {},
        pauses: [],
        submissions: [],
      };
      state.sessions.push(s);
      return sessionPayload(s);
    },

    session(id) {
      const s = getSession(id);
      if (s.status !== "active") throw new ApiError("This session has ended; open its review instead.", 410);
      return sessionPayload(s);
    },

    timer: (id) => timerState(getSession(id)),

    save(id, body) {
      const s = getSession(id);
      saveCode(s, body);
      return { ok: true, timer: timerState(s) };
    },

    pause(id) {
      const s = getSession(id);
      pause(s);
      return timerState(s);
    },

    resume(id) {
      const s = getSession(id);
      resume(s);
      return timerState(s);
    },

    // Run (the shown tests of levels 1..current) or Submit (hidden ones too). A submit that
    // passes everything completes the current level and unlocks the next.
    async execute(id, kind, body) {
      let s = getSession(id);
      saveCode(s, body);
      persist();
      const { code, problem_id: problemId } = s;
      const level = Math.min(s.current_level, bundle.levels.length);
      const file = await testsFile("coding", problemId);
      const tests = file.tests.filter((t) => t.level <= level && (kind === "submit" || t.visibility === "shown"));
      const { run, lint } = await runTestsIn(languageOf(s), { code, file, tests, track: "coding", level });
      const { shown, breakdown, allPassed } = summarizeCoding(tests, run);

      readState(); // the run took a while: build on what's stored now
      s = getSession(id);
      (s.submissions ??= []).push({
        kind, level, elapsed: elapsed(s), at: clock(), all_passed: allPassed, breakdown, lint_count: lint.issues.length,
      });
      let unlocked = null;
      if (kind === "submit" && allPassed && s.current_level === level && level <= bundle.levels.length) {
        s.completions[level] ??= elapsed(s);
        s.current_level = level + 1;
        unlocked = { completed: level, new_level: level + 1 };
      }
      persist();
      return {
        kind,
        level,
        all_passed: allPassed,
        import_error: run.import_error,
        import_stdout: run.import_stdout,
        compile_error: run.compile_error ?? false, // Java and C++: import_error is the compiler's
        crashed: run.crashed,
        timed_out: run.timed_out,
        ms: run.ms,
        shown,
        breakdown, // hidden tests: counts only, never inputs or outputs
        lint,
        unlocked,
        session: unlocked ? sessionPayload(s) : null,
      };
    },

    run: (id, body) => endpoints.execute(id, "run", body),
    submit: (id, body) => endpoints.execute(id, "submit", body),

    async scratch(id, body) {
      const s = getSession(id);
      saveCode(s, body);
      persist();
      const { code, scratch, problem_id: problemId } = s;
      return runScratchIn(languageOf(s), { code, scratch, track: "coding", problemId });
    },

    lint(id, body) {
      const s = getSession(id);
      return lintIn(languageOf(s), { code: body?.code ?? "", track: "coding", problemId: s.problem_id });
    },

    async format(body) {
      try {
        return await deps.ruff.format(body?.code ?? "", lintSettings("coding"));
      } catch (err) {
        return { code: null, error: err.message };
      }
    },

    hint: (id, body) => logHint(getSession(id), body),
    feedback: (id, body) => saveFeedback(getSession(id), body),

    // What the AI interviewer judges against (see design.interviewer).
    interviewer(id) {
      const { hints_md, reference_code } = problemData(getSession(id).problem_id);
      return { hints_md, reference_code };
    },

    end(id, body) {
      const s = getSession(id);
      if (body && s.paused_at === null && s.status === "active") saveCode(s, body);
      finish(s);
      return { ok: true, id };
    },

    review(id) {
      const s = getSession(id);
      if (s.status !== "finished") {
        throw new ApiError("Reviews (hints, analysis, reference) unlock when the session ends.");
      }
      const data = problemData(s.problem_id);
      return {
        id: s.id,
        problem: data.problem,
        mode: s.mode,
        started_at: s.started_at,
        finished_at: s.finished_at,
        results: results(s),
        pauses: s.pauses,
        submissions: s.submissions ?? [],
        levels: levelSummaries(data),
        hints_html: data.hints_html,
        analysis_html: data.analysis_html,
        references: references(data),
        language: languageOf(s),
        files: fileNames(data, languageOf(s)),
        code: s.code,
        conventions_html: bundle.conventions_html,
        asked: askedOf(s),
        feedback: s.feedback ?? null,
      };
    },

    history() {
      const titles = Object.fromEntries(bundle.problems.map((p) => [p.problem.id, p.problem.title]));
      return {
        sessions: [...state.sessions].reverse().map((s) => {
          const res = results(s);
          return {
            id: s.id,
            problem_id: s.problem_id,
            problem_title: titles[s.problem_id] ?? s.problem_id,
            mode: s.mode,
            language: languageOf(s),
            status: s.status,
            started_at: s.started_at,
            elapsed: res.elapsed,
            time_limit: res.time_limit,
            levels: res.levels.map(({ level, completed_at, split, target }) => ({ level, completed_at, split, target })),
            timed_levels: res.timed.levels_completed,
            final_levels: res.final.levels_completed,
            pauses: res.pauses,
            current_level: s.current_level,
          };
        }),
      };
    },
  };

  // ---------------------------------------------------------------- system design
  // Kept in state.design so it shares the storage key, and the clock helpers above, with coding.
  function designState() {
    state.design ??= { nextId: 1, sessions: [] };
    return state.design;
  }

  function designData(questionId) {
    const found = bundle.design.questions.find((q) => isItem(q.question.id, questionId));
    if (!found) throw new ApiError(`Unknown question '${questionId}'`, 404);
    return found;
  }

  function getDesignSession(id) {
    const s = designState().sessions.find((x) => x.id === id);
    if (!s) throw new ApiError("Session not found.", 404);
    return s;
  }

  const activeDesign = () => [...designState().sessions].reverse().find((s) => s.status === "active") ?? null;

  const designSizes = (data) => [bundle.design.checklist.length, data.key_points.length];

  function designScore(s, [checklistSize, keyPointsSize]) {
    if (!s.assessment) return null;
    const checklist = s.assessment.checklist.filter((i) => i < checklistSize).length;
    const keyPoints = s.assessment.key_points.filter((i) => i < keyPointsSize).length;
    return {
      done: checklist + keyPoints,
      total: checklistSize + keyPointsSize,
      checklist,
      key_points: keyPoints,
    };
  }

  // The round is one block of time: the clock, overtime and pauses. (Sessions from before kept a
  // step_starts map, which nothing reads any more.)
  function designResults(s) {
    const spent = elapsed(s);
    return {
      time_limit: s.time_limit,
      elapsed: spent,
      overtime_seconds: Math.max(0, spent - s.time_limit),
      pauses: pauseSummary(s.pauses),
    };
  }

  // Replace the whiteboard. Refused while paused or finished.
  function saveDesign(s, body) {
    requireEditable(s);
    const board = body?.board;
    if (board != null) {
      if (typeof board !== "object" || Array.isArray(board)) throw new ApiError("board must be an object.", 400);
      s.board = board;
    }
  }

  // Sessions from before the whiteboard kept per-step notes and a diagram; the diagram's model is
  // a subset of the board's, so it opens as the board.
  const boardOf = (s) => s.board ?? s.diagram ?? {};
  // Those notes, for the review: [{title, text}] in step order, empty ones left out.
  const notesOf = (s) => bundle.design.steps
    .map(({ step, title }) => ({ title: `${step}. ${title}`, text: (s.notes?.[step] ?? "").trim() }))
    .filter((n) => n.text);

  // The session payload carries no hints, key points or reference design: the interviewer's notes
  // come from their own route, for the AI request only.
  function designPayload(s) {
    return {
      id: s.id,
      question: designData(s.question_id).question,
      mode: s.mode,
      status: s.status,
      board: boardOf(s),
      asked: askedOf(s),
      timer: timerState(s),
    };
  }

  const design = {
    listQuestions() {
      const attempts = {};
      const best = {};
      for (const s of designState().sessions) {
        attempts[s.question_id] = (attempts[s.question_id] ?? 0) + 1;
        const data = bundle.design.questions.find((q) => q.question.id === s.question_id);
        const got = data && designScore(s, designSizes(data));
        if (got && (!best[s.question_id] || got.done > best[s.question_id].done)) best[s.question_id] = got;
      }
      return {
        questions: bundle.design.questions.map(({ question }) => ({
          ...question,
          attempts: attempts[question.id] ?? 0,
          best: best[question.id] ?? null,
        })),
        time_limit: bundle.design.time_limit,
      };
    },

    framework() {
      const { checklist, time_limit: timeLimit, guide_html: guide, walkthrough_html: walkthrough } = bundle.design;
      return { checklist, time_limit: timeLimit, guide_html: guide, walkthrough_html: walkthrough };
    },

    study(questionId, kind) {
      if (!["hints", "reference"].includes(kind)) throw new ApiError(`Unknown view '${kind}'`, 404);
      const data = designData(questionId);
      const live = activeDesign();
      if (live && live.question_id === data.question.id) {
        throw new ApiError("This question is in a running session. End the session to open it.");
      }
      const out = { question: data.question, kind, hints: data.hints };
      if (kind === "reference") {
        out.reference_html = data.reference_html;
        out.key_points = data.key_points;
      }
      return out;
    },

    active() {
      const s = activeDesign();
      if (!s) return { session: null };
      return {
        session: {
          id: s.id,
          question: designData(s.question_id).question,
          mode: s.mode,
          timer: timerState(s),
        },
      };
    },

    choose({ prefer_unseen: preferUnseen = true } = {}) {
      return pickUnseen(bundle.design.questions, (q) => q.question.id, designState().sessions.map((s) => s.question_id), preferUnseen);
    },

    start({ question_id: questionId, mode }) {
      const data = designData(questionId);
      if (!["strict", "pausable"].includes(mode)) throw new ApiError("Mode must be 'strict' or 'pausable'.", 400);
      if (activeDesign()) {
        throw new ApiError("Finish or end your system design session before starting another.");
      }
      const store = designState();
      const s = {
        id: store.nextId++,
        question_id: data.question.id,
        mode,
        status: "active",
        started_at: clock(),
        time_limit: bundle.design.time_limit,
        paused_at: null,
        total_paused: 0,
        board: {},
        asked: [], // hints from the AI interviewer: {at, profile, question, answer, source}
        assessment: null,
        finished_at: null,
        final_elapsed: null,
        pauses: [],
      };
      store.sessions.push(s);
      return designPayload(s);
    },

    session(id) {
      const s = getDesignSession(id);
      if (s.status !== "active") throw new ApiError("This session has ended; open its review instead.", 410);
      return designPayload(s);
    },

    timer: (id) => timerState(getDesignSession(id)),

    save(id, body) {
      const s = getDesignSession(id);
      saveDesign(s, body);
      return { ok: true, timer: timerState(s) };
    },

    pause(id) {
      const s = getDesignSession(id);
      pause(s);
      return timerState(s);
    },

    resume(id) {
      const s = getDesignSession(id);
      resume(s);
      return timerState(s);
    },

    hint: (id, body) => logHint(getDesignSession(id), body),
    feedback: (id, body) => saveFeedback(getDesignSession(id), body),

    // What the AI interviewer judges against, for the API request. Never shown on the page; only
    // while the session runs (afterwards the review has all of it).
    interviewer(id) {
      const s = getDesignSession(id);
      if (s.status !== "active") throw new ApiError("This session has ended; open its review instead.", 410);
      const data = designData(s.question_id);
      return {
        hard_part: data.hints.hard_part,
        building_blocks: data.hints.building_blocks,
        key_points: data.key_points,
        reference_md: data.reference_md ?? "",
      };
    },

    end(id, body) {
      const s = getDesignSession(id);
      if (body && s.paused_at === null && s.status === "active") saveDesign(s, body);
      finish(s);
      return { ok: true, id };
    },

    review(id) {
      const s = getDesignSession(id);
      if (s.status !== "finished") {
        throw new ApiError("The review (reference design, self-check) opens when the session ends.");
      }
      const data = designData(s.question_id);
      return {
        id: s.id,
        question: data.question,
        hints: data.hints,
        mode: s.mode,
        started_at: s.started_at,
        finished_at: s.finished_at,
        results: designResults(s),
        pauses: s.pauses,
        notes: notesOf(s),
        board: boardOf(s),
        asked: askedOf(s),
        checklist: bundle.design.checklist,
        key_points: data.key_points,
        assessment: s.assessment,
        score: designScore(s, designSizes(data)),
        reference_html: data.reference_html,
        reference_md: data.reference_md ?? "", // for the interviewer's review
        feedback: s.feedback ?? null,
      };
    },

    // Which checklist items and key points you ticked (indices). Only after the session.
    assess(id, body) {
      const s = getDesignSession(id);
      if (s.status !== "finished") throw new ApiError("Self-review opens when the session ends.");
      const sizes = designSizes(designData(s.question_id));
      const picked = { checklist: body?.checklist ?? [], key_points: body?.key_points ?? [] };
      Object.keys(picked).forEach((name, n) => {
        const items = picked[name];
        if (!Array.isArray(items) || items.some((i) => !Number.isInteger(i) || i < 0 || i >= sizes[n])) {
          throw new ApiError(`${name}: item index out of range.`, 400);
        }
        picked[name] = [...new Set(items)].sort((a, b) => a - b);
      });
      s.assessment = picked;
      return { assessment: picked, score: designScore(s, sizes) };
    },

    history() {
      return {
        sessions: [...designState().sessions].reverse().map((s) => {
          const data = bundle.design.questions.find((q) => q.question.id === s.question_id);
          const res = designResults(s);
          return {
            id: s.id,
            question_id: s.question_id,
            question_title: data ? data.question.title : s.question_id,
            mode: s.mode,
            status: s.status,
            started_at: s.started_at,
            elapsed: res.elapsed,
            time_limit: res.time_limit,
            pauses: res.pauses,
            asked: askedOf(s).length,
            score: data ? designScore(s, designSizes(data)) : null,
          };
        }),
      };
    },
  };

  // ---------------------------------------------------------------- algorithms
  // Kept in state.algo. Run checks the examples; Submit adds the hidden tests, and the first
  // submit that passes them all marks the problem solved (solved_at, in elapsed seconds).
  function algoState() {
    state.algo ??= { nextId: 1, sessions: [] };
    return state.algo;
  }

  function algoData(problemId) {
    const found = bundle.algo.problems.find((p) => isItem(p.problem.id, problemId));
    if (!found) throw new ApiError(`Unknown problem '${problemId}'`, 404);
    return found;
  }

  function getAlgoSession(id) {
    const s = algoState().sessions.find((x) => x.id === id);
    if (!s) throw new ApiError("Session not found.", 404);
    return s;
  }

  const activeAlgo = () => [...algoState().sessions].reverse().find((s) => s.status === "active") ?? null;

  // What the solver sees: the statement and the examples (the shown tests).
  const algoQuestion = (data) => ({
    statement_html: data.statement_html,
    params: data.params,
    examples: data.examples,
  });

  function algoPayload(s) {
    const data = algoData(s.problem_id);
    const language = languageOf(s);
    return {
      id: s.id,
      problem: data.problem,
      mode: s.mode,
      status: s.status,
      language,
      files: fileNames(data, language),
      // The method to write, in that language (Python's is in the starter code)
      signature: language === "python" ? null : data.langs[language].signature,
      ...algoQuestion(data),
      code: s.code,
      scratch: s.scratch,
      solved_at: s.solved_at ?? null,
      timer: timerState(s),
      asked: askedOf(s),
    };
  }

  const passedCount = (sub) => sub.shown_passed + sub.hidden_passed;

  // The submit that passed the most tests (the earliest of equals), optionally by a time.
  function bestSubmit(submits, before) {
    const pool = submits.filter((x) => before == null || x.elapsed <= before);
    if (!pool.length) return null;
    const best = pool.reduce((a, b) => (passedCount(b) > passedCount(a) || (passedCount(b) === passedCount(a) && b.elapsed < a.elapsed) ? b : a));
    return {
      passed: passedCount(best),
      total: best.shown_total + best.hidden_total,
      elapsed: best.elapsed,
      too_slow: best.too_slow,
    };
  }

  // The timed result (by the limit) and the final one (including overtime).
  function algoResults(s) {
    const limit = s.time_limit;
    const subs = s.submissions ?? [];
    const submits = subs.filter((x) => x.kind === "submit");
    const solvedAt = s.solved_at ?? null;
    const spent = elapsed(s);
    return {
      time_limit: limit,
      elapsed: spent,
      overtime_seconds: Math.max(0, spent - limit),
      solved_at: solvedAt,
      timed: { solved: solvedAt !== null && solvedAt <= limit, best: bestSubmit(submits, limit) },
      final: { solved: solvedAt !== null, best: bestSubmit(submits, null) },
      pauses: pauseSummary(s.pauses),
      runs: subs.length - submits.length,
      submits: submits.length,
    };
  }

  // Full detail for the shown tests; counts only for the hidden ones.
  function summarizeAlgo(tests, run) {
    const shown = [];
    const counts = { shown_passed: 0, shown_total: 0, hidden_passed: 0, hidden_total: 0, too_slow: 0 };
    let allPassed = run.import_error === null && run.crashed === null;
    for (const test of tests) {
      const result = run.results[test.id] ?? null;
      const passed = Boolean(result?.passed);
      allPassed &&= passed;
      counts[`${test.visibility}_total`] += 1;
      counts[`${test.visibility}_passed`] += passed ? 1 : 0;
      counts.too_slow += tooSlow(result) ? 1 : 0;
      if (test.visibility === "shown") {
        const steps = result?.steps ?? [];
        // A class design's test is many calls: keep each one's result, and say which failed.
        const design = "init" in test;
        const bad = steps.find((s) => s.ok === false);
        shown.push({
          id: test.id,
          name: test.name,
          passed,
          ran: result !== null,
          actual: design ? (bad ? `${bad.call}(${bad.args}) returned ${bad.actual}` : null) : (steps[0]?.actual ?? null),
          ...(design && { steps: steps.map((s) => ({ ok: s.ok !== false, actual: s.actual ?? null })) }),
          error: result?.error ?? null,
          stdout: result?.stdout ?? "",
          ms: result?.ms ?? null,
        });
      }
    }
    return { shown, counts, allPassed };
  }

  const algo = {
    listProblems() {
      const stats = {};
      for (const s of algoState().sessions) {
        const st = (stats[s.problem_id] ??= { attempts: 0, solved: false, solved_in_time: false, best_time: null });
        st.attempts += 1;
        if (s.solved_at != null) {
          st.solved = true;
          st.solved_in_time ||= s.solved_at <= s.time_limit;
          if (st.best_time === null || s.solved_at < st.best_time) st.best_time = s.solved_at;
        }
      }
      const empty = { attempts: 0, solved: false, solved_in_time: false, best_time: null };
      return {
        problems: bundle.algo.problems.map(({ problem }) => ({ ...problem, ...(stats[problem.id] ?? empty) })),
        minutes: bundle.algo.minutes,
        patterns: bundle.algo.patterns,
      };
    },

    study(problemId, kind) {
      if (!["question", "hints", "solution"].includes(kind)) throw new ApiError(`Unknown view '${kind}'`, 404);
      const data = algoData(problemId);
      const live = activeAlgo();
      if (live && live.problem_id === data.problem.id) {
        throw new ApiError("This problem is in a running session. End the session to open it.");
      }
      const out = { problem: data.problem, kind };
      if (kind === "question") return { ...out, ...algoQuestion(data) };
      out.foundations = data.foundations;
      out.hints_html = data.hints_html;
      if (kind === "solution") Object.assign(out, { explanation_html: data.explanation_html, references: references(data) });
      return out;
    },

    active() {
      const s = activeAlgo();
      if (!s) return { session: null };
      return {
        session: {
          id: s.id,
          problem: algoData(s.problem_id).problem,
          mode: s.mode,
          solved_at: s.solved_at ?? null,
          timer: timerState(s),
        },
      };
    },

    choose({ prefer_unseen: preferUnseen = true, difficulty = null, pattern = null } = {}) {
      if (!bundle.algo.problems.length) throw new ApiError("No algorithm problems are built. Run tools/build_algo.py.", 500);
      const pool = bundle.algo.problems.filter(({ problem }) => (difficulty == null || problem.difficulty === difficulty)
        && (pattern == null || problem.patterns.includes(pattern)));
      if (!pool.length) throw new ApiError("No problem matches those filters.", 400);
      return pickUnseen(pool, (p) => p.problem.id, algoState().sessions.map((s) => s.problem_id), preferUnseen);
    },

    start({ problem_id: problemId, mode, language = "python" }) {
      checkLanguage(language);
      const data = algoData(problemId);
      if (!["strict", "pausable"].includes(mode)) throw new ApiError("Mode must be 'strict' or 'pausable'.", 400);
      if (activeAlgo()) throw new ApiError("Finish or end your algorithms session before starting another.");
      const store = algoState();
      const s = {
        id: store.nextId++,
        problem_id: data.problem.id,
        mode,
        status: "active",
        started_at: clock(),
        time_limit: data.problem.minutes * 60,
        paused_at: null,
        total_paused: 0,
        language,
        code: inLanguage(data, language).starter_code,
        scratch: inLanguage(data, language).scratch_starter,
        solved_at: null,
        finished_at: null,
        final_elapsed: null,
        pauses: [],
        submissions: [],
      };
      store.sessions.push(s);
      return algoPayload(s);
    },

    session(id) {
      const s = getAlgoSession(id);
      if (s.status !== "active") throw new ApiError("This session has ended; open its review instead.", 410);
      return algoPayload(s);
    },

    timer: (id) => timerState(getAlgoSession(id)),

    save(id, body) {
      const s = getAlgoSession(id);
      saveCode(s, body);
      return { ok: true, timer: timerState(s) };
    },

    pause(id) {
      const s = getAlgoSession(id);
      pause(s);
      return timerState(s);
    },

    resume(id) {
      const s = getAlgoSession(id);
      resume(s);
      return timerState(s);
    },

    async execute(id, kind, body) {
      let s = getAlgoSession(id);
      saveCode(s, body);
      persist();
      const { code, problem_id: problemId } = s;
      const file = await testsFile("algo", problemId);
      const tests = file.tests.filter((t) => kind === "submit" || t.visibility === "shown");
      const { run, lint } = await runTestsIn(languageOf(s), { code, file, tests, track: "algo" });
      const { shown, counts, allPassed } = summarizeAlgo(tests, run);

      readState(); // the run took a while: build on what's stored now
      s = getAlgoSession(id);
      const spent = elapsed(s);
      (s.submissions ??= []).push({
        kind, elapsed: spent, at: clock(), all_passed: allPassed, ...counts, lint_count: lint.issues.length,
      });
      let solved = false;
      if (kind === "submit" && allPassed && (s.solved_at ?? null) === null) {
        s.solved_at = spent;
        solved = true;
      }
      persist();
      return {
        kind,
        all_passed: allPassed,
        import_error: run.import_error,
        import_stdout: run.import_stdout,
        compile_error: run.compile_error ?? false, // Java and C++: import_error is the compiler's
        crashed: run.crashed,
        timed_out: run.timed_out,
        stopped: run.stopped, // a test hit its time limit; the tests after it didn't run
        ms: run.ms,
        shown,
        counts, // hidden tests: counts only, never inputs or outputs
        lint,
        solved, // this submit solved it for the first time
        solved_at: s.solved_at ?? null,
        timer: timerState(s),
      };
    },

    run: (id, body) => algo.execute(id, "run", body),
    submit: (id, body) => algo.execute(id, "submit", body),

    async scratch(id, body) {
      const s = getAlgoSession(id);
      saveCode(s, body);
      persist();
      const { code, scratch, problem_id: problemId } = s;
      return runScratchIn(languageOf(s), { code, scratch, track: "algo", problemId });
    },

    lint(id, body) {
      const s = getAlgoSession(id);
      return lintIn(languageOf(s), { code: body?.code ?? "", track: "algo", problemId: s.problem_id });
    },

    hint: (id, body) => logHint(getAlgoSession(id), body),
    feedback: (id, body) => saveFeedback(getAlgoSession(id), body),

    interviewer(id) {
      const { hints_md, reference_code, problem } = algoData(getAlgoSession(id).problem_id);
      return { hints_md, reference_code, patterns: problem.patterns };
    },

    end(id, body) {
      const s = getAlgoSession(id);
      if (body && s.paused_at === null && s.status === "active") saveCode(s, body);
      finish(s);
      return { ok: true, id };
    },

    review(id) {
      const s = getAlgoSession(id);
      if (s.status !== "finished") throw new ApiError("The review (hints, explanation, solution) opens when it ends.");
      const data = algoData(s.problem_id);
      return {
        id: s.id,
        problem: data.problem,
        mode: s.mode,
        started_at: s.started_at,
        finished_at: s.finished_at,
        results: algoResults(s),
        pauses: s.pauses,
        submissions: s.submissions ?? [],
        ...algoQuestion(data),
        hints_html: data.hints_html,
        explanation_html: data.explanation_html,
        foundations: data.foundations,
        references: references(data),
        language: languageOf(s),
        files: fileNames(data, languageOf(s)),
        code: s.code,
        asked: askedOf(s),
        feedback: s.feedback ?? null,
      };
    },

    history() {
      return {
        sessions: [...algoState().sessions].reverse().map((s) => {
          const data = bundle.algo.problems.find((p) => p.problem.id === s.problem_id);
          const res = algoResults(s);
          return {
            id: s.id,
            problem_id: s.problem_id,
            problem_title: data ? data.problem.title : s.problem_id,
            difficulty: data ? data.problem.difficulty : null,
            mode: s.mode,
            language: languageOf(s),
            status: s.status,
            started_at: s.started_at,
            elapsed: res.elapsed,
            time_limit: res.time_limit,
            solved_at: res.solved_at,
            timed: res.timed,
            final: res.final,
            pauses: res.pauses,
          };
        }),
      };
    },
  };

  // ---------------------------------------------------------------- behavioral
  // Kept in state.behavioral. A session is one question or a round of several, answered one after
  // another on one clock; each answer is what you typed (recordings are in recorder.js's store).
  function behavioralState() {
    state.behavioral ??= { nextId: 1, sessions: [] };
    return state.behavioral;
  }

  function behavioralQuestion(id) {
    const found = bundle.behavioral?.questions.find((q) => isItem(q.id, id));
    if (!found) throw new ApiError(`Unknown question '${id}'`, 404);
    return found;
  }

  function getBehavioral(id) {
    const s = behavioralState().sessions.find((x) => x.id === id);
    if (!s) throw new ApiError("Session not found.", 404);
    return s;
  }

  const activeBehavioral = () => [...behavioralState().sessions].reverse().find((s) => s.status === "active") ?? null;
  const questionText = ({ id, number, title, prompt, theme }) => ({ id, number, title, prompt, theme });

  // Ticked key points over all of a session's questions, or null before you've reviewed it.
  function behavioralScore(s) {
    if (!s.assessment) return null;
    const known = s.question_ids.map((id) => bundle.behavioral.questions.find((q) => q.id === id)).filter(Boolean);
    return {
      done: known.reduce((sum, q) => sum + (s.assessment[q.id] ?? []).filter((i) => i < q.points).length, 0),
      total: known.reduce((sum, q) => sum + q.points, 0),
    };
  }

  function behavioralPayload(s) {
    return {
      id: s.id,
      questions: s.question_ids.map((id) => questionText(behavioralQuestion(id))),
      index: s.index,
      answers: s.answers,
      mode: s.mode,
      status: s.status,
      asked: askedOf(s),
      timer: timerState(s),
    };
  }

  const ROUND = 4; // questions in a random round
  const behavioral = {
    listQuestions() {
      const attempts = {};
      const best = {};
      for (const s of behavioralState().sessions) {
        for (const id of s.question_ids) {
          attempts[id] = (attempts[id] ?? 0) + 1;
          if (s.assessment?.[id]) best[id] = Math.max(best[id] ?? 0, s.assessment[id].length);
        }
      }
      const { questions = [], themes = [], minutes = 0 } = bundle.behavioral ?? {};
      return {
        questions: questions.map((q) => ({ ...q, attempts: attempts[q.id] ?? 0, best: best[q.id] ?? null })),
        themes, minutes, round: Math.min(ROUND, questions.length),
      };
    },

    guide: () => bundle.behavioral.guide,

    // Everything about one question. Refused while a session that asks it is running.
    study(id) {
      const q = behavioralQuestion(id);
      if (activeBehavioral()?.question_ids.includes(q.id)) {
        throw new ApiError("This question is in a running session. End the session to open it.");
      }
      return { question: questionText(q), ...bundle.behavioral.details[q.id] };
    },

    active() {
      const s = activeBehavioral();
      if (!s) return { session: null };
      return { session: { id: s.id, questions: s.question_ids.map((id) => questionText(behavioralQuestion(id))), mode: s.mode, timer: timerState(s) } };
    },

    // question_id: practice that one; without it, a round of ROUND on different themes.
    start({ question_id: questionId = null, mode, prefer_unseen: preferUnseen = true }) {
      if (!["strict", "pausable"].includes(mode)) throw new ApiError("Mode must be 'strict' or 'pausable'.", 400);
      if (activeBehavioral()) throw new ApiError("Finish or end your behavioral session before starting another.");
      let ids = questionId == null ? [] : [behavioralQuestion(questionId).id];
      if (!ids.length) {
        const tried = behavioralState().sessions.flatMap((s) => s.question_ids);
        const themes = new Set();
        const rest = [...bundle.behavioral.questions];
        while (ids.length < ROUND && rest.length) {
          const fresh = rest.filter((q) => !themes.has(q.theme));
          const id = pickUnseen(fresh.length ? fresh : rest, (q) => q.id, tried, preferUnseen);
          const [q] = rest.splice(rest.findIndex((x) => x.id === id), 1);
          themes.add(q.theme);
          ids = [...ids, id];
        }
      }
      const store = behavioralState();
      const s = {
        id: store.nextId++,
        question_ids: ids,
        index: 0,
        answers: {}, // question id -> {text, at: when you moved on to it}
        mode,
        status: "active",
        started_at: clock(),
        time_limit: ids.length * bundle.behavioral.minutes * 60,
        paused_at: null,
        total_paused: 0,
        asked: [], // {at, profile, question, answer, source, question_id}
        assessment: null, // question id -> the key points you ticked
        finished_at: null,
        final_elapsed: null,
        pauses: [],
      };
      s.answers[ids[0]] = { text: "", at: 0 };
      store.sessions.push(s);
      return behavioralPayload(s);
    },

    session(id) {
      const s = getBehavioral(id);
      if (s.status !== "active") throw new ApiError("This session has ended; open its review instead.", 410);
      return behavioralPayload(s);
    },

    timer: (id) => timerState(getBehavioral(id)),

    // {answers: {question id: text}, index: the question on screen}
    save(id, body) {
      const s = getBehavioral(id);
      requireEditable(s);
      for (const [q, text] of Object.entries(body?.answers ?? {})) {
        if (!s.question_ids.includes(q) || typeof text !== "string") throw new ApiError("answers must be text, by question id.", 400);
        s.answers[q] = { at: elapsed(s), ...s.answers[q], text: text.slice(0, 20000) };
      }
      if (body?.index != null) {
        if (!Number.isInteger(body.index) || !s.question_ids[body.index]) throw new ApiError("index is out of range.", 400);
        s.index = body.index;
        s.answers[s.question_ids[s.index]] ??= { text: "", at: elapsed(s) };
      }
      return { ok: true, timer: timerState(s) };
    },

    pause(id) { const s = getBehavioral(id); pause(s); return timerState(s); },
    resume(id) { const s = getBehavioral(id); resume(s); return timerState(s); },

    hint(id, body) {
      const s = getBehavioral(id);
      const res = logHint(s, body);
      res.hint.question_id = s.question_ids[s.index];
      return res;
    },
    feedback: (id, body) => saveFeedback(getBehavioral(id), body),

    // The question on screen, for the interviewer: what it judges, and follow-ups to ask.
    interviewer(id) {
      const s = getBehavioral(id);
      const { looks_for, key_points, pitfalls, follow_ups, senior } = bundle.behavioral.details[s.question_ids[s.index]];
      return { looks_for, key_points, pitfalls, follow_ups, senior };
    },

    end(id, body) {
      const s = getBehavioral(id);
      if (body && s.paused_at === null && s.status === "active") behavioral.save(id, body);
      finish(s);
      return { ok: true, id };
    },

    review(id) {
      const s = getBehavioral(id);
      if (s.status !== "finished") throw new ApiError("The review opens when the session ends.");
      return {
        id: s.id,
        mode: s.mode,
        started_at: s.started_at,
        questions: s.question_ids.map((q) => ({
          question: questionText(behavioralQuestion(q)),
          answer: s.answers[q] ?? null, // null: you didn't get to it
          ...bundle.behavioral.details[q],
        })),
        results: designResults(s),
        assessment: s.assessment ?? {},
        score: behavioralScore(s),
        asked: askedOf(s),
        feedback: s.feedback ?? null,
      };
    },

    // {question id: [key point indices]}
    assess(id, body) {
      const s = getBehavioral(id);
      if (s.status !== "finished") throw new ApiError("Self-review opens when the session ends.");
      const picked = {};
      for (const [q, items] of Object.entries(body ?? {})) {
        const { points } = behavioralQuestion(q);
        if (!s.question_ids.includes(q) || !Array.isArray(items) || items.some((i) => !Number.isInteger(i) || i < 0 || i >= points)) {
          throw new ApiError(`${q}: item index out of range.`, 400);
        }
        picked[q] = [...new Set(items)].sort((a, b) => a - b);
      }
      s.assessment = { ...s.assessment, ...picked };
      return { assessment: s.assessment, score: behavioralScore(s) };
    },

    history() {
      return {
        sessions: [...behavioralState().sessions].reverse().map((s) => {
          const res = designResults(s);
          const titles = s.question_ids.map((id) => bundle.behavioral.questions.find((q) => q.id === id)?.title ?? id);
          return {
            id: s.id, question_ids: s.question_ids, question_titles: titles, mode: s.mode, status: s.status,
            started_at: s.started_at, elapsed: res.elapsed, time_limit: res.time_limit, pauses: res.pauses,
            asked: askedOf(s).length, score: behavioralScore(s),
          };
        }),
      };
    },
  };

  // ---------------------------------------------------------------- stories and interview plans
  // Small lists you edit: {nextId, items}, newest change first. The fields are cleaned on the way
  // in, so an imported file can't put anything else in them.
  const listOf = (name) => (state[name] ??= { nextId: 1, items: [] });
  const isDay = (d) => /^\d{4}-\d{2}-\d{2}$/.test(d ?? "");
  const ROUNDS = ["coding", "algo", "design", "behavioral", "tech"];
  const CLEAN = {
    stories(body) {
      const title = clip(body?.title, 200);
      if (!title) throw new ApiError("Give the story a title.", 400);
      const themes = (Array.isArray(body.themes) ? body.themes : []).filter((t) => bundle.behavioral?.themes.includes(t));
      const parts = Object.fromEntries(["situation", "task", "action", "result"].map((k) => [k, clip(body[k], 5000)]));
      return { title, themes: [...new Set(themes)], ...parts };
    },
    plans(body) {
      const company = clip(body?.company, 200);
      if (!company) throw new ApiError("Say which company or interview the plan is for.", 400);
      if (body.date && !isDay(body.date)) throw new ApiError("The date must be a day, YYYY-MM-DD.", 400);
      const rounds = ROUNDS.filter((r) => (body.rounds ?? []).includes(r));
      if (!rounds.length) throw new ApiError("Pick at least one kind of round to practice for.", 400);
      return {
        company, role: clip(body.role, 200), date: body.date || null, rounds,
        minutes: Math.min(480, Math.max(15, Math.round(Number(body.minutes)) || 60)),
        app: clip(body.app, 300) || null, // the tracker's key for the application, if it came from there
      };
    },
  };
  const lists = {
    all: (name) => ({ items: [...listOf(name).items].sort((a, b) => b.updated_at - a.updated_at) }),
    add(name, body) {
      const store = listOf(name);
      const item = { id: store.nextId++, ...CLEAN[name](body), created_at: clock(), updated_at: clock() };
      store.items.push(item);
      return item;
    },
    change(name, id, body) {
      const item = listOf(name).items.find((x) => x.id === Number(id));
      if (!item) throw new ApiError("That one isn't here any more.", 404);
      return Object.assign(item, CLEAN[name](body), { updated_at: clock() });
    },
    remove(name, id) {
      const store = listOf(name);
      store.items = store.items.filter((x) => x.id !== Number(id));
      return { ok: true };
    },
  };

  // ---------------------------------------------------------------- foundations and tech
  // Every page is rendered by the build into a file of its own; the track is the first captured
  // group.
  function foundations(track) {
    return bundle.foundations?.[track] ?? { cards: [] };
  }

  const learn = {
    list: (track) => ({ pages: foundations(track).cards }),
    page(track, slug) {
      const page = foundations(track).pages?.[slug];
      if (!page) throw new ApiError(`Unknown page '${slug}'`, 404);
      return page;
    },
    // A tech investigation's project, for the file browser.
    files(track, slug) {
      const project = foundations(track).projects?.[slug];
      if (!project) throw new ApiError(`Page '${slug}' has no project folder`, 404);
      return project;
    },
  };

  // ---------------------------------------------------------------- history export and import
  // History lives in this browser only, so it can be saved to a file and loaded elsewhere (another
  // browser, or the site at another address). tools/export_history.py writes the same format.
  const TRACKS = {
    coding: { list: () => state, key: "problem_id", isId: (x) => typeof x === "string" },
    algo: { list: algoState, key: "problem_id", isId: (x) => typeof x === "string" },
    design: { list: designState, key: "question_id", isId: (x) => typeof x === "string" },
    behavioral: { list: behavioralState, key: "question_ids", isId: (x) => Array.isArray(x) && x.length > 0 && x.every((id) => typeof id === "string") },
  };
  const LISTS = { stories: "title", plans: "company" }; // the lists you edit, and what names an item

  const backup = {
    export() {
      const out = { format: BACKUP_FORMAT, version: 1, exported_at: clock() };
      for (const [track, { list }] of Object.entries(TRACKS)) out[track] = { sessions: list().sessions };
      for (const name of Object.keys(LISTS)) out[name] = { items: listOf(name).items };
      return out;
    },

    // Adds the file's sessions to this browser's history, skipping ones it already has (same
    // question, same start time). Imported sessions get new ids.
    import(body) {
      if (body?.format !== BACKUP_FORMAT || !Number.isInteger(body.version)) {
        throw new ApiError("That file isn't a history export from this app.", 400);
      }
      if (body.version > 1) throw new ApiError("That export is from a newer version of the app.", 400);
      const added = {};
      for (const [track, { list, key, isId }] of Object.entries(TRACKS)) {
        const store = list();
        const incoming = body[track]?.sessions ?? [];
        if (!Array.isArray(incoming)) throw new ApiError(`${track}: sessions must be a list.`, 400);
        const have = new Set(store.sessions.map((s) => `${s[key]}@${s.started_at}`));
        let count = 0;
        for (const raw of incoming) {
          if (!raw || !isId(raw[key]) || typeof raw.started_at !== "number") {
            throw new ApiError(`${track}: a session is missing its ${key} or started_at.`, 400);
          }
          if (have.has(`${raw[key]}@${raw.started_at}`)) continue;
          const s = structuredClone(raw);
          s.id = store.nextId++;
          // Only one session per track can be running: if this browser has one, an imported
          // running session ends, where it was paused or else now.
          if (s.status === "active" && store.sessions.some((x) => x.status === "active")) {
            if (s.paused_at === null) s.paused_at = clock();
            s.final_elapsed = elapsed({ ...s, status: "active" }, s.paused_at);
            s.finished_at = s.paused_at;
            s.status = "finished";
          }
          store.sessions.push(s);
          have.add(`${raw[key]}@${raw.started_at}`);
          count += 1;
        }
        store.sessions.sort((a, b) => a.started_at - b.started_at);
        added[track] = count;
      }
      for (const [name, label] of Object.entries(LISTS)) {
        const store = listOf(name);
        added[name] = 0;
        for (const raw of Array.isArray(body[name]?.items) ? body[name].items : []) {
          if (store.items.some((x) => x[label] === raw?.[label] && x.created_at === raw?.created_at)) continue;
          const times = { created_at: Number(raw?.created_at) || clock(), updated_at: Number(raw?.updated_at) || clock() };
          store.items.push({ id: store.nextId++, ...CLEAN[name](raw), ...times });
          added[name] += 1;
        }
      }
      return { ok: true, added };
    },
  };

  // ---------------------------------------------------------------- routes
  // [method, path pattern, handler]; captured groups are passed first (ids as numbers).
  const E = endpoints;
  const D = design;
  const A = algo;
  const B = behavioral;
  const ROUTES = [
    ["GET", /^\/api\/problems$/, E.listProblems],
    ["GET", /^\/api\/problems\/([\w-]+)\/([\w-]+)$/, E.study],
    ["GET", /^\/api\/active$/, E.active],
    ["POST", /^\/api\/sessions$/, E.start],
    ["GET", /^\/api\/sessions\/(\d+)$/, E.session],
    ["GET", /^\/api\/sessions\/(\d+)\/timer$/, E.timer],
    ["PUT", /^\/api\/sessions\/(\d+)\/code$/, E.save],
    ["POST", /^\/api\/sessions\/(\d+)\/pause$/, E.pause],
    ["POST", /^\/api\/sessions\/(\d+)\/resume$/, E.resume],
    ["POST", /^\/api\/sessions\/(\d+)\/run$/, E.run],
    ["POST", /^\/api\/sessions\/(\d+)\/submit$/, E.submit],
    ["POST", /^\/api\/sessions\/(\d+)\/scratch$/, E.scratch],
    ["POST", /^\/api\/sessions\/(\d+)\/lint$/, E.lint],
    ["POST", /^\/api\/format$/, E.format],
    ["POST", /^\/api\/sessions\/(\d+)\/end$/, E.end],
    ["POST", /^\/api\/sessions\/(\d+)\/hints$/, E.hint],
    ["GET", /^\/api\/sessions\/(\d+)\/interviewer$/, E.interviewer],
    ["PUT", /^\/api\/sessions\/(\d+)\/feedback$/, E.feedback],
    ["GET", /^\/api\/sessions\/(\d+)\/review$/, E.review],
    ["GET", /^\/api\/history$/, E.history],
    ["GET", /^\/api\/backup$/, backup.export],
    ["POST", /^\/api\/backup$/, backup.import],
    ["GET", /^\/api\/design\/questions$/, D.listQuestions],
    ["GET", /^\/api\/design\/framework$/, D.framework],
    ["GET", /^\/api\/design\/questions\/([\w-]+)\/([\w-]+)$/, D.study],
    ["GET", /^\/api\/design\/active$/, D.active],
    ["POST", /^\/api\/design\/sessions$/, D.start],
    ["GET", /^\/api\/design\/sessions\/(\d+)$/, D.session],
    ["GET", /^\/api\/design\/sessions\/(\d+)\/timer$/, D.timer],
    ["PUT", /^\/api\/design\/sessions\/(\d+)\/board$/, D.save],
    ["POST", /^\/api\/design\/sessions\/(\d+)\/hints$/, D.hint],
    ["GET", /^\/api\/design\/sessions\/(\d+)\/interviewer$/, D.interviewer],
    ["POST", /^\/api\/design\/sessions\/(\d+)\/pause$/, D.pause],
    ["POST", /^\/api\/design\/sessions\/(\d+)\/resume$/, D.resume],
    ["POST", /^\/api\/design\/sessions\/(\d+)\/end$/, D.end],
    ["GET", /^\/api\/design\/sessions\/(\d+)\/review$/, D.review],
    ["PUT", /^\/api\/design\/sessions\/(\d+)\/assessment$/, D.assess],
    ["PUT", /^\/api\/design\/sessions\/(\d+)\/feedback$/, D.feedback],
    ["GET", /^\/api\/design\/history$/, D.history],
    ["GET", /^\/api\/algo\/problems$/, A.listProblems],
    ["GET", /^\/api\/algo\/problems\/([\w-]+)\/([\w-]+)$/, A.study],
    ["GET", /^\/api\/algo\/active$/, A.active],
    ["POST", /^\/api\/algo\/sessions$/, A.start],
    ["GET", /^\/api\/algo\/sessions\/(\d+)$/, A.session],
    ["GET", /^\/api\/algo\/sessions\/(\d+)\/timer$/, A.timer],
    ["PUT", /^\/api\/algo\/sessions\/(\d+)\/code$/, A.save],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/pause$/, A.pause],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/resume$/, A.resume],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/run$/, A.run],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/submit$/, A.submit],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/scratch$/, A.scratch],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/lint$/, A.lint],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/end$/, A.end],
    ["GET", /^\/api\/algo\/sessions\/(\d+)\/review$/, A.review],
    ["POST", /^\/api\/algo\/sessions\/(\d+)\/hints$/, A.hint],
    ["GET", /^\/api\/algo\/sessions\/(\d+)\/interviewer$/, A.interviewer],
    ["PUT", /^\/api\/algo\/sessions\/(\d+)\/feedback$/, A.feedback],
    ["GET", /^\/api\/algo\/history$/, A.history],
    ["GET", /^\/api\/behavioral\/questions$/, B.listQuestions],
    ["GET", /^\/api\/behavioral\/questions\/([\w-]+)$/, B.study],
    ["GET", /^\/api\/behavioral\/guide$/, B.guide],
    ["GET", /^\/api\/behavioral\/active$/, B.active],
    ["POST", /^\/api\/behavioral\/sessions$/, B.start],
    ["GET", /^\/api\/behavioral\/sessions\/(\d+)$/, B.session],
    ["GET", /^\/api\/behavioral\/sessions\/(\d+)\/timer$/, B.timer],
    ["PUT", /^\/api\/behavioral\/sessions\/(\d+)\/answers$/, B.save],
    ["POST", /^\/api\/behavioral\/sessions\/(\d+)\/hints$/, B.hint],
    ["GET", /^\/api\/behavioral\/sessions\/(\d+)\/interviewer$/, B.interviewer],
    ["POST", /^\/api\/behavioral\/sessions\/(\d+)\/pause$/, B.pause],
    ["POST", /^\/api\/behavioral\/sessions\/(\d+)\/resume$/, B.resume],
    ["POST", /^\/api\/behavioral\/sessions\/(\d+)\/end$/, B.end],
    ["GET", /^\/api\/behavioral\/sessions\/(\d+)\/review$/, B.review],
    ["PUT", /^\/api\/behavioral\/sessions\/(\d+)\/assessment$/, B.assess],
    ["PUT", /^\/api\/behavioral\/sessions\/(\d+)\/feedback$/, B.feedback],
    ["GET", /^\/api\/behavioral\/history$/, B.history],
    ["GET", /^\/api\/(stories|plans)$/, lists.all],
    ["POST", /^\/api\/(stories|plans)$/, lists.add],
    ["PUT", /^\/api\/(stories|plans)\/(\d+)$/, lists.change],
    ["DELETE", /^\/api\/(stories|plans)\/(\d+)$/, lists.remove],
    ["GET", /^\/api\/(design|algo)\/foundations$/, learn.list],
    ["GET", /^\/api\/(design|algo)\/foundations\/([\w-]+)$/, learn.page],
    ["GET", /^\/api\/(tech)\/pages$/, learn.list],
    ["GET", /^\/api\/(tech)\/pages\/([\w-]+)$/, learn.page],
    ["GET", /^\/api\/(tech)\/pages\/([\w-]+)\/files$/, learn.files],
  ];
  // Routes whose first captured group is a session id, by track.
  const SESSION_ROUTES = [
    [E, "coding", getSession, (s) => s.problem_id],
    [A, "algo", getAlgoSession, (s) => s.problem_id],
    [D, "design", getDesignSession, (s) => s.question_id],
    [B, "behavioral", getBehavioral, () => "all"],
  ];
  const SESSION_CALLS = ["session", "timer", "save", "pause", "resume", "run", "submit", "scratch", "lint", "hint", "feedback", "interviewer", "assess", "end", "review"];
  const sessionRoute = new Map(SESSION_ROUTES.flatMap((r) => SESSION_CALLS.filter((c) => r[0][c]).map((c) => [r[0][c], r])));

  // The item whose details a request needs, as [track, id], or null. Starts that name no item
  // get their random one here, so its details can load first.
  function needs(fn, args, body) {
    const own = sessionRoute.get(fn);
    if (own) {
      const [, track, get, itemOf] = own;
      return [track, itemOf(get(args[0]))];
    }
    if (fn === E.study) return ["coding", problemData(args[0]).problem.id];
    if (fn === A.study) return ["algo", algoData(args[0]).problem.id];
    if (fn === D.study) return ["design", designData(args[0]).question.id];
    if (fn === D.framework) return ["design", "framework"];
    if ([B.study, B.guide, B.start].includes(fn)) return ["behavioral", "all"];
    if (fn === E.start) return ["coding", problemData(body.problem_id ??= E.choose(body)).problem.id];
    if (fn === A.start) return ["algo", algoData(body.problem_id ??= A.choose(body)).problem.id];
    if (fn === D.start) return ["design", designData(body.question_id ??= D.choose(body)).question.id];
    if (fn === learn.page || fn === learn.files) {
      const [track, slug] = args;
      const card = foundations(track).cards.find((c) => c.slug === slug);
      if (!card) throw new ApiError(`Unknown page '${slug}'`, 404);
      if (fn === learn.files && !card.project) throw new ApiError(`Page '${slug}' has no project folder`, 404);
      return [`learn-${track}`, fn === learn.files ? `${slug}.files` : slug];
    }
    return null;
  }

  async function handle(method, path, body) {
    await loadBundle();
    for (const [m, pattern, fn] of ROUTES) {
      const match = m === method && path.split("?")[0].match(pattern);
      if (!match) continue;
      readState();
      const args = match.slice(1);
      if (sessionRoute.has(fn)) args[0] = Number(args[0]);
      const request = body && { ...body }; // needs() fills in a random start's pick
      const item = needs(fn, args, request);
      if (item) {
        await ensure(item);
        readState(); // another tab may have saved while the details loaded
      }
      const out = fn(...args, request);
      // Handlers that run code are async and store their own changes, before and after the run.
      if (out instanceof Promise) return structuredClone(await out);
      if (method !== "GET") persist();
      return structuredClone(out);
    }
    throw new ApiError(`Not found: ${method} ${path}`, 404);
  }

  return { handle };
}

let backend = null;

// The app's backend (common.js api() calls this).
export function handle(method, path, body) {
  backend ??= createBackend(browserDeps());
  return backend.handle(method, path, body);
}

// Start loading a session's language (Python and ruff, or a compiler), so the first Run or lint
// doesn't wait for it (session pages).
export function warmUp(language = "python") {
  if (language === "python") {
    python.warmUp().catch(() => { /* reported when a run needs it */ });
    ruff.warmUp().catch(() => { /* reported by lint */ });
  } else {
    ({ java, cpp })[language].warmUp().catch(() => { /* reported when a run needs it */ });
  }
}

// Free what warmUp() started (leaving a session page).
export function coolDown() {
  python.coolDown();
  java.coolDown();
  cpp.coolDown();
}
