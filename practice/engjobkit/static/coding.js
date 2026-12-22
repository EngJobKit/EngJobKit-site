// The 90-minute coding assessment: the problem list, one problem's own page, the session (four
// levels, the editor, Run, Submit with the hidden tests, the AI interviewer), the review and the
// history table. Pages return their cleanup, if they need one.

import {
  $app, api, bindRows, chooseMode, confirmSpoil, dragGutter, esc, fmtClock, fmtDate, fmtDelta, go,
  guardSpoilers, languageLabel, languageNote, levelDots, lintSeverity, lintText, loadErrorHtml,
  loadMonaco, modal, MONACO_LANGUAGE, onRunnerStatus, plural, resizableSplit, rowLink,
  solutionBlock, storage, toast, topnav,
} from "./common.js";
import { coolDown, warmUp } from "./backend.js";
import {
  conversationHtml, conversationTab, createInterviewer, interviewPaneHtml, plainText,
  recordButtonHtml, showFeedback, showRecordings,
} from "./interview.js";
import { slugOf } from "./routes.js";

const MINUTES = 90;
const STUDY_VIEWS = [["question", "Question"], ["hints", "Hints"], ["reference", "Solution"]];

// ---------------------------------------------------------------- coding: problem list
export async function renderCodingHome() {
  const [{ problems }, { session: active }] = await Promise.all([
    api("GET", "/api/problems"), api("GET", "/api/active"),
  ]);
  const preferUnseen = storage("engjobkit-prefer-unseen") !== "0";

  const banner = active ? `<div class="banner">
      <div><strong>Session in progress:</strong> ${esc(active.problem.title)} ·
        ${active.mode} · Level ${Math.min(active.current_level, 4)} ·
        <span class="mono">${active.timer.paused ? "paused" : active.timer.overtime ? "overtime" : fmtClock(active.timer.remaining) + " left"}</span></div>
      <div style="display:flex;gap:8px"><button class="primary" data-resume>Resume</button>
        <button class="danger" data-end-active>End session</button></div>
    </div>` : "";

  const cards = problems.map((p) => {
    // While a session on this problem is running, its spoilers stay shut.
    const inSession = active && active.problem.id === p.id;
    const studyButtons = STUDY_VIEWS.map(([view, label]) =>
      `<button class="small" data-study="${view}" data-pid="${esc(p.id)}" ${inSession ? 'disabled title="Locked during a session on this problem"' : ""}>${label}</button>`,
    ).join("");
    return `<article class="problem-card">
      <span class="num">PROBLEM ${p.number}</span>
      <h3><a href="#/problem/${esc(p.id)}">${esc(p.title)}</a></h3>
      <p>${esc(p.summary)}</p>
      <div class="study-links">${studyButtons}</div>
      <div class="meta">
        <span class="dim" style="font-size:12px">${p.attempts ? `${p.attempts} attempt${p.attempts > 1 ? "s" : ""} · best ${levelDots(p.best_timed_levels || 0)}` : "Not attempted"}</span>
        <button class="primary small" data-start="${esc(p.id)}" ${active ? "disabled" : ""}>Start</button>
      </div>
    </article>`;
  }).join("");

  $app.innerHTML = `${topnav("coding")}<main class="page">
    <h1>90-minute coding assessment</h1>
    <p class="lead">Four levels per problem. Pass every shown and hidden test to unlock the next.</p>
    ${banner}
    <h2 class="section-title">Problems</h2>
    <div class="random-row">
      <button data-random ${active ? "disabled" : ""}>🎲 Random problem</button>
      <label><input type="checkbox" data-unseen ${preferUnseen ? "checked" : ""}> Prefer problems I haven't tried</label>
    </div>
    <div class="problem-grid">${cards || '<p class="dim">No problems are built yet. Run <code>tools/build_problem.py --all</code>.</p>'}</div>
  </main>`;

  const unseenBox = $app.querySelector("[data-unseen]");
  unseenBox.addEventListener("change", () => storage("engjobkit-prefer-unseen", unseenBox.checked ? "1" : "0"));

  const start = (problemId) => startSession({ problem_id: problemId, prefer_unseen: unseenBox.checked });
  $app.querySelectorAll("[data-start]").forEach((b) => b.addEventListener("click", () => start(b.dataset.start)));
  $app.querySelectorAll("[data-study]").forEach((b) => b.addEventListener("click", async () => {
    const problem = problems.find((p) => p.id === b.dataset.pid);
    if (!problem.attempts && !(await confirmSpoil(problem.title, "question, hints or reference solution"))) return;
    go(`#/problem/${b.dataset.pid}/${b.dataset.study}`);
  }));
  $app.querySelector("[data-random]").addEventListener("click", () => start(null));
  $app.querySelector("[data-resume]")?.addEventListener("click", () => go(`#/session/${active.id}`));
  $app.querySelector("[data-end-active]")?.addEventListener("click", async () => {
    if (await confirmEnd()) {
      await api("POST", `/api/sessions/${active.id}/end`);
      go(`#/review/${active.id}`);
    }
  });
}

async function startSession(body) {
  const choice = await chooseMode(MINUTES, "Level 1 only", { languages: true });
  if (!choice) return;
  try {
    const s = await api("POST", "/api/sessions", { ...body, mode: choice.mode, language: choice.language });
    go(`#/session/${s.id}`);
  } catch (err) { toast(err.message, "bad"); }
}

function confirmEnd() {
  return modal({
    title: "End this session?",
    body: "<p>Your score locks, and the hints, analysis and solution unlock.</p>",
    actions: [{ label: "Keep working", value: false, kind: "ghost" }, { label: "End & review", value: true, kind: "primary" }],
  });
}

// ---------------------------------------------------------------- session
export async function renderSession(sessionId) {
  let session;
  try {
    session = await api("GET", `/api/sessions/${sessionId}`);
  } catch (err) {
    if (err.status === 410) { go(`#/review/${sessionId}`, { replace: true }); return undefined; }
    throw err;
  }
  const language = session.language;
  const files = session.files;
  warmUp(language); // load Python and ruff (or the compiler) now, so the first Run doesn't wait
  const monaco = await loadMonaco();

  const st = {
    session,
    timer: { ...session.timer, syncedAt: performance.now() },
    selectedLevel: Math.min(session.current_level, 4),
    interviewer: false, // the statement pane shows the interviewer instead of a level
    unread: 0,
    file: "solution",
    resultsTab: "tests",
    busy: false,
    busyText: "Running…",
    dirty: false,
    lastSaved: null,
    lastResult: null,
    lint: { issues: [], error: null },
    scratchOut: null,
    timeUpShown: storage(`engjobkit-timeup-${sessionId}`) === "1",
  };

  $app.innerHTML = `<div class="session">
    <div class="session-bar">
      <a href="#/coding" class="ghost" title="Back to problems" style="color:var(--text-dim)">←</a>
      <span class="title">${esc(session.problem.title)}</span>
      <span class="level-pills" data-pills></span>
      <span class="mode-badge">${session.mode}</span>
      <span class="spacer"></span>
      ${recordButtonHtml()}
      <span class="timer" data-timer>--:--</span>
      <button data-pause class="${session.mode === "pausable" ? "" : "hidden"}">Pause</button>
      <button data-end class="danger">End session</button>
    </div>
    <div class="workspace" data-workspace>
      <section class="statement-pane" data-blur>
        <div class="tabs tight" data-level-tabs></div>
        <div class="scroll" data-statement></div>
        <div class="ask-side hidden" data-interviewer>${interviewPaneHtml()}</div>
      </section>
      <div class="gutter" data-gutter-x></div>
      <section class="code-pane" data-blur>
        <div class="editor-toolbar">
          <div class="file-tabs">
            <button class="file-tab active" data-file="solution">${esc(files.solution)}</button>
            <button class="file-tab" data-file="scratch">${esc(files.scratch)}</button>
            <button class="file-tab" data-file="tests" title="The shown tests for your unlocked levels. Submit also runs hidden tests.">${esc(files.tests)} <span class="ro">read-only</span></button>
          </div>
          <span class="save-state" data-save-state></span>
          <button data-format title="Format with ruff (Shift+Alt+F)" class="${language === "python" ? "" : "hidden"}">Format</button>
          <button data-scratch title="Run ${esc(files.scratch)}">Run scratch</button>
          <button data-run title="Run shown tests (Ctrl+Enter)">▶ Run <kbd>Ctrl+↵</kbd></button>
          <button data-submit class="primary" title="Run shown + hidden tests (Ctrl+Shift+Enter)">Submit <kbd style="color:#dfe8ff;border-color:#9bb8ff">Ctrl+⇧+↵</kbd></button>
        </div>
        <div class="editor-host" data-editor-host></div>
        <div class="gutter horizontal" data-gutter-y></div>
        <div class="results-pane">
          <div class="tabs" data-result-tabs></div>
          <div class="scroll"><div class="results-body" data-results></div></div>
        </div>
      </section>
    </div>
  </div>`;

  const q = (sel) => $app.querySelector(sel);
  const workspace = q("[data-workspace]");

  // ----- editors
  const solutionModel = monaco.editor.createModel(session.code, MONACO_LANGUAGE[language]);
  const scratchModel = monaco.editor.createModel(session.scratch, MONACO_LANGUAGE[language]);
  const testsModel = monaco.editor.createModel(session.tests_source, MONACO_LANGUAGE[language]);
  const editor = monaco.editor.create(q("[data-editor-host]"), {
    model: solutionModel,
    theme: "vs-dark",
    fontSize: 14,
    fontFamily: "'Cascadia Code', 'JetBrains Mono', Consolas, monospace",
    minimap: { enabled: false },
    automaticLayout: true,
    tabSize: 4,
    insertSpaces: true,
    rulers: [100],
    scrollBeyondLastLine: false,
    renderWhitespace: "selection",
    padding: { top: 8 },
    fixedOverflowWidgets: true,
    // While readOnly is set, also mark the hidden textarea readonly so mobile keeps its keyboard closed.
    domReadOnly: true,
  });

  const formatProvider = monaco.languages.registerDocumentFormattingEditProvider("python", {
    async provideDocumentFormattingEdits(model) {
      try {
        const res = await api("POST", "/api/format", { code: model.getValue() });
        if (res.error) { toast("Format failed: fix syntax errors first", "bad"); return []; }
        return [{ range: model.getFullModelRange(), text: res.code }];
      } catch (err) { toast(err.message, "bad"); return []; }
    },
  });

  const markDirty = () => { st.dirty = true; renderSaveState(); scheduleLint(); };
  const subs = [solutionModel.onDidChangeContent(markDirty), scratchModel.onDidChangeContent(markDirty)];

  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => doRun("run"));
  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter, () => doRun("submit"));
  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyS, () => save());

  // ----- saving
  function renderSaveState() {
    const el = q("[data-save-state]");
    if (!el) return;
    el.textContent = st.dirty ? "Unsaved…" : st.lastSaved ? "Saved" : "";
  }

  async function save() {
    if (!st.dirty || st.timer.paused) return;
    const body = { code: solutionModel.getValue(), scratch: scratchModel.getValue() };
    st.dirty = false;
    try {
      const res = await api("PUT", `/api/sessions/${sessionId}/code`, body);
      st.lastSaved = Date.now();
      if (res?.timer) syncTimer(res.timer);
    } catch (err) {
      st.dirty = true;
      if (err.status !== 409) toast(`Autosave failed: ${err.message}`, "bad");
    }
    renderSaveState();
  }
  const autosave = setInterval(save, 3000);
  const beforeUnload = () => { save(); };
  window.addEventListener("beforeunload", beforeUnload);

  // ----- lint (idle + every run/submit)
  let lintTimer = null;
  function scheduleLint() {
    clearTimeout(lintTimer);
    lintTimer = setTimeout(runLint, 1500);
  }
  async function runLint() {
    if (st.timer.paused) return;
    try {
      setLint(await api("POST", `/api/sessions/${sessionId}/lint`, { code: solutionModel.getValue() }));
    } catch { /* lint is best-effort */ }
  }
  function setLint(lint) {
    st.lint = lint;
    monaco.editor.setModelMarkers(solutionModel, "lint", lint.issues.map((i) => ({
      startLineNumber: i.row, startColumn: i.col, endLineNumber: i.end_row,
      endColumn: Math.max(i.end_col, i.col + 1),
      message: `${i.message} (${i.code})`,
      severity: lintSeverity(monaco, i.code),
      source: lintText(language).head,
    })));
    renderResultTabs();
    if (st.resultsTab === "lint") renderResults();
  }

  // ----- the interviewer, and recording
  const interviewer = createInterviewer({
    track: "coding",
    sessionId,
    base: `/api/sessions/${sessionId}`,
    asked: session.asked,
    context: () => ({
      question: questionOf(st.session.problem, st.session.levels), code: solutionModel.getValue(), language, result: resultText(st.lastResult),
    }),
    clock: () => ({ elapsed: currentElapsed(), limit: st.timer.limit, paused: Boolean(st.timer.paused) }),
    pause: async () => {
      if (session.mode === "pausable" && !st.timer.paused && currentElapsed() < st.timer.limit) await togglePause();
    },
    onAsked: (hint, { unasked }) => {
      if (st.interviewer) return;
      st.unread += 1;
      renderStatement();
      if (unasked) toast("The interviewer has a question for you.");
    },
  });

  // ----- timer
  function syncTimer(t) { st.timer = { ...t, syncedAt: performance.now() }; renderTimer(); }
  function currentElapsed() {
    const t = st.timer;
    if (t.paused || t.status !== "active") return t.elapsed;
    return t.elapsed + (performance.now() - t.syncedAt) / 1000;
  }
  function renderTimer() {
    const el = q("[data-timer]");
    if (!el) return;
    const elapsed = currentElapsed();
    const remaining = st.timer.limit - elapsed;
    el.className = "timer";
    if (st.timer.paused) {
      el.classList.add("paused");
      el.textContent = `⏸ ${fmtClock(remaining)}`;
    } else if (remaining <= 0) {
      el.classList.add("overtime");
      el.textContent = `+${fmtClock(-remaining)} over`;
      if (!st.timeUpShown) { st.timeUpShown = true; storage(`engjobkit-timeup-${sessionId}`, "1"); showTimeUp(); }
    } else {
      if (remaining <= 300) el.classList.add("critical");
      else if (remaining <= 900) el.classList.add("low");
      el.textContent = fmtClock(remaining);
    }
    interviewer.tick();
    el.title = `Elapsed ${fmtClock(elapsed)} of ${fmtClock(st.timer.limit)}`;
    const pauseBtn = q("[data-pause]");
    if (pauseBtn) {
      pauseBtn.textContent = st.timer.paused ? "Resume" : "Pause";
      pauseBtn.disabled = !st.timer.paused && remaining <= 0;
    }
  }
  const tick = setInterval(renderTimer, 250);
  const resync = setInterval(async () => {
    try { syncTimer(await api("GET", `/api/sessions/${sessionId}/timer`)); } catch { /* offline */ }
  }, 15000);

  async function showTimeUp() {
    const done = st.session.levels.filter((l) => l.completed_at != null).length;
    const choice = await modal({
      title: "⏰ Time's up",
      body: `<p>Timed score: <strong>${done} of 4 levels</strong> (locked).</p>
        <p>Keep going and anything you finish counts as overtime.</p>`,
      actions: [{ label: "Keep going (overtime)", value: "keep", kind: "ghost" }, { label: "End & review", value: "end", kind: "primary" }],
    });
    if (choice === "end") await endSession(false);
  }

  // ----- pause overlay
  function applyPaused() {
    const paused = st.timer.paused;
    $app.querySelectorAll("[data-blur]").forEach((el) => el.classList.toggle("blurred", paused));
    syncReadOnly();
    let overlay = q("[data-overlay]");
    if (paused && !overlay) {
      overlay = document.createElement("div");
      overlay.className = "overlay";
      overlay.dataset.overlay = "";
      overlay.innerHTML = `<div class="card"><h2>Paused</h2>
        <p>Your work is hidden while paused. This pause is recorded.</p>
        <button class="primary" data-resume>Resume</button></div>`;
      overlay.querySelector("[data-resume]").onclick = togglePause;
      workspace.appendChild(overlay);
    } else if (!paused && overlay) {
      overlay.remove();
    }
    q("[data-run]").disabled = q("[data-submit]").disabled = q("[data-scratch]").disabled = paused || st.busy;
    interviewer.paused(Boolean(paused));
  }

  async function togglePause() {
    try {
      if (!st.timer.paused) await save();
      const t = await api("POST", `/api/sessions/${sessionId}/${st.timer.paused ? "resume" : "pause"}`);
      syncTimer(t);
      applyPaused();
    } catch (err) { toast(err.message, "bad"); }
  }

  // ----- statement
  function renderLevelPills() {
    const pills = [1, 2, 3, 4].map((lv) => {
      const info = st.session.levels.find((l) => l.level === lv);
      const cls = info?.completed_at != null ? "done" : lv === st.session.current_level ? "current" : "";
      const label = info?.completed_at != null ? `L${lv} ✓` : lv > st.session.current_level ? `L${lv} 🔒` : `L${lv}`;
      return `<span class="level-pill ${cls}" title="${info ? esc(info.title) : "Locked"}">${label}</span>`;
    });
    q("[data-pills]").innerHTML = pills.join("");
  }

  function renderStatement() {
    const tabs = st.session.levels.map((l) => {
      const done = l.completed_at != null;
      return `<button class="tab ${!st.interviewer && l.level === st.selectedLevel ? "active" : ""}" data-level="${l.level}">
        Level ${l.level}${done ? ' <span class="badge good">✓</span>' : ""}</button>`;
    });
    const locked = [];
    for (let lv = st.session.levels.length + 1; lv <= 4; lv++) {
      locked.push(`<button class="tab" disabled title="Pass all tests to unlock">Level ${lv} 🔒</button>`);
    }
    q("[data-level-tabs]").innerHTML = `${tabs.join("")}${locked.join("")}
      <button class="tab ${st.interviewer ? "active" : ""}" data-show-interviewer>Interviewer${st.unread ? ` <span class="badge warnb">${st.unread}</span>` : ""}</button>`;
    q("[data-level-tabs]").querySelectorAll("[data-level]").forEach((b) => {
      b.onclick = () => { st.selectedLevel = Number(b.dataset.level); st.interviewer = false; renderStatement(); };
    });
    q("[data-show-interviewer]").onclick = () => { st.interviewer = true; st.unread = 0; renderStatement(); interviewer.render(); };
    q("[data-statement]").classList.toggle("hidden", st.interviewer);
    q("[data-interviewer]").classList.toggle("hidden", !st.interviewer);
    const info = st.session.levels.find((l) => l.level === st.selectedLevel);
    const target = st.session.pacing[info.level];
    const doneNote = info.completed_at != null
      ? `<div class="passed-note">✓ Passed at ${fmtClock(info.completed_at)} (target ${fmtClock(target)})</div>` : "";
    const allDone = st.session.all_levels_done
      ? `<div class="callout good" style="margin:12px 22px 0"><strong>All four levels complete.</strong>
          <span class="dim">End the session to review it.</span></div>` : "";
    q("[data-statement]").innerHTML = `${allDone}
      <details class="conventions"><summary>Conventions (apply to every level)</summary>
        <div class="md">${st.session.conventions_html}</div></details>
      <div class="statement">
        <h2>Level ${info.level}: ${esc(info.title)}</h2>
        <div class="level-meta">Pacing target: done by ${fmtClock(target)} · Class <code>${esc(st.session.problem.class_name)}</code></div>
        ${languageNote(language)}
        ${info.statement_html}
        ${doneNote}
        <div class="stub-box">
          <header><span>Level ${info.level} method stubs</span>
            <span><button class="small" data-copy-stubs>Copy</button>
            <button class="small" data-insert-stubs title="Insert at the cursor in ${esc(files.solution)}">Insert at cursor</button></span></header>
          <pre>${esc(info.stubs)}</pre>
        </div>
      </div>`;
    q("[data-copy-stubs]").onclick = async () => {
      try { await navigator.clipboard.writeText(info.stubs); toast("Stubs copied"); } catch { toast("Clipboard unavailable", "bad"); }
    };
    q("[data-insert-stubs]").onclick = () => insertStubs(info.stubs);
  }

  function insertStubs(text) {
    if (st.timer.paused) return;
    switchFile("solution");
    const pos = editor.getPosition() || { lineNumber: solutionModel.getLineCount(), column: 1 };
    const range = new monaco.Range(pos.lineNumber, 1, pos.lineNumber, 1);
    editor.executeEdits("stubs", [{ range, text: `${text}\n`, forceMoveMarkers: true }]);
    editor.focus();
  }

  // ----- files
  const models = { solution: solutionModel, scratch: scratchModel, tests: testsModel };
  // The tests file is never editable; the other files lock while the session is paused.
  function syncReadOnly() {
    editor.updateOptions({ readOnly: st.timer.paused || st.file === "tests" });
    q("[data-format]").disabled = st.file === "tests";
  }
  function switchFile(name) {
    st.file = name;
    editor.setModel(models[name]);
    syncReadOnly();
    $app.querySelectorAll("[data-file]").forEach((b) => b.classList.toggle("active", b.dataset.file === name));
  }
  $app.querySelectorAll("[data-file]").forEach((b) => { b.onclick = () => switchFile(b.dataset.file); });

  // ----- results
  function renderResultTabs() {
    const r = st.lastResult;
    let testBadge = "";
    if (r) {
      const counts = totals(r);
      const good = r.all_passed;
      testBadge = `<span class="badge ${good ? "good" : "bad"}">${counts.passed}/${counts.total}</span>`;
    }
    const lintCount = st.lint.issues.length;
    const lintBadge = `<span class="badge ${lintCount ? "warnb" : ""}">${lintCount}</span>`;
    const tabs = [
      ["tests", `Tests ${testBadge}`],
      ["lint", `Lint ${lintBadge}`],
      ["scratch", "Scratch output"],
    ];
    q("[data-result-tabs]").innerHTML = tabs.map(([key, label]) =>
      `<button class="tab ${st.resultsTab === key ? "active" : ""}" data-rtab="${key}">${label}</button>`).join("");
    q("[data-result-tabs]").querySelectorAll("[data-rtab]").forEach((b) => {
      b.onclick = () => { st.resultsTab = b.dataset.rtab; renderResultTabs(); renderResults(); };
    });
  }

  function totals(r) {
    let passed = 0, total = 0;
    for (const c of Object.values(r.breakdown)) {
      passed += c.shown_passed + (r.kind === "submit" ? c.hidden_passed : 0);
      total += c.shown_total + (r.kind === "submit" ? c.hidden_total : 0);
    }
    return { passed, total };
  }

  function renderResults() {
    const el = q("[data-results]");
    if (st.resultsTab === "lint") { el.innerHTML = renderLint(); bindLint(el); return; }
    if (st.busy) { el.innerHTML = `<div class="empty">${esc(st.busyText)}</div>`; return; }
    if (st.resultsTab === "scratch") { el.innerHTML = renderScratch(); return; }
    const r = st.lastResult;
    if (!r) {
      el.innerHTML = `<div class="empty"><kbd>Ctrl+↵</kbd> Run checks the shown tests (<code>${esc(files.tests)}</code>) in full.
        <kbd>Ctrl+⇧+↵</kbd> Submit adds the hidden tests (counts only) and unlocks the next level when all pass.</div>`;
      return;
    }
    el.innerHTML = renderTestResult(r);
  }

  function renderTestResult(r) {
    const { passed, total } = totals(r);
    const parts = [];
    const kindLabel = r.kind === "submit" ? "Submit (shown + hidden)" : "Run (shown tests)";
    parts.push(`<div class="summary-row">
      <strong>${kindLabel}</strong>
      <span class="chip ${r.all_passed ? "good" : "bad"}">${passed}/${total} passed</span>
      <span class="faint">Levels 1–${r.level} · ${r.ms} ms</span></div>`);
    if (r.unlocked) {
      const msg = r.unlocked.new_level > 4 ? "All four levels complete!" : `Level ${r.unlocked.new_level} unlocked.`;
      parts.push(`<div class="callout good"><strong>Level ${r.unlocked.completed} passed.</strong> ${msg}</div>`);
    } else if (r.kind === "run" && r.all_passed) {
      parts.push(`<div class="callout info">All shown tests pass. <strong>Submit</strong> to run the hidden tests.</div>`);
    }
    parts.push(loadErrorHtml(r));
    if (r.crashed) parts.push(`<div class="callout bad"><strong>Test process crashed</strong><pre>${esc(r.crashed)}</pre></div>`);
    if (r.timed_out) parts.push(`<div class="callout bad"><strong>Timed out.</strong> Unfinished tests count as failed.</div>`);

    const rows = Object.entries(r.breakdown).sort().map(([lv, c]) => {
      const hidden = r.kind === "submit"
        ? `<td class="${c.hidden_passed === c.hidden_total ? "pass" : "fail"}">${c.hidden_passed}/${c.hidden_total}</td>`
        : '<td class="faint">submit to run</td>';
      return `<tr><td>Level ${lv}</td><td class="${c.shown_passed === c.shown_total ? "pass" : "fail"}">${c.shown_passed}/${c.shown_total}</td>${hidden}</tr>`;
    });
    parts.push(`<table class="level-results"><tr><th>Level</th><th>Shown</th><th>Hidden</th></tr>${rows.join("")}</table>`);

    for (const t of r.shown) {
      const open = !t.passed ? "open" : "";
      const steps = t.steps.map((s, i) => {
        const bad = s.ok === false;
        const mark = bad ? '<span class="fail">✗</span>' : s.checked ? '<span class="pass">✓</span>' : '<span class="faint">·</span>';
        return `<tr class="${bad ? "bad" : ""}"><td class="mark">${mark}</td><td class="faint">${i + 1}</td>
          <td class="call">${esc(s.call)}(${esc(s.args)})</td>
          <td>${s.checked ? esc(s.expect) : '<span class="faint">(not checked)</span>'}</td>
          <td>${esc(s.actual)}</td></tr>`;
      }).join("");
      const notRun = t.total_steps - t.steps.length;
      parts.push(`<details class="test" ${open}>
        <summary>${t.passed ? '<span class="pass">✓</span>' : '<span class="fail">✗</span>'}
          <span class="test-name">${esc(t.name)}</span>
          <span class="faint mono" style="font-size:12px">L${t.level} · ${t.total_steps} steps</span></summary>
        <div class="body">
          ${t.error ? `<div class="callout bad"><pre>${esc(t.error)}</pre></div>` : ""}
          ${t.steps.length ? `<table class="steps"><tr><th></th><th>#</th><th>Call</th><th>Expected</th><th>Got</th></tr>${steps}</table>` : ""}
          ${notRun > 0 && t.ran ? `<div class="faint" style="margin-top:6px">${notRun} more step${notRun > 1 ? "s" : ""} not run (stops at the first failure).</div>` : ""}
          ${!t.ran ? '<div class="faint">Not run.</div>' : ""}
          ${t.stdout ? `<div class="block-label">stdout</div><pre class="out">${esc(t.stdout)}</pre>` : ""}
        </div></details>`);
    }
    if (r.kind === "submit") {
      parts.push('<p class="faint" style="font-size:12px">Hidden tests show pass counts only.</p>');
    }
    return parts.join("");
  }

  function renderLint() {
    const { issues, error } = st.lint;
    if (error) return `<div class="callout bad"><pre>${esc(error)}</pre></div>`;
    const text = lintText(language);
    if (!issues.length) return `<div class="empty">${text.none}</div>`;
    return `<p class="faint" style="margin-top:0;font-size:12px">${text.head} · informational, never blocks a level. Click an issue to jump to it.</p>
      <ul class="lint-list">${issues.map((i, n) => `<li data-issue="${n}">
        <span class="pos">${i.row}:${i.col}</span><span class="code">${esc(i.code)}</span>
        <span>${esc(i.message)}${i.fixable ? ' <span class="faint">(auto-fixable)</span>' : ""}</span></li>`).join("")}</ul>`;
  }
  function bindLint(el) {
    el.querySelectorAll("[data-issue]").forEach((li) => {
      li.onclick = () => {
        const i = st.lint.issues[Number(li.dataset.issue)];
        switchFile("solution");
        editor.revealLineInCenter(i.row);
        editor.setPosition({ lineNumber: i.row, column: i.col });
        editor.focus();
      };
    });
  }

  function renderScratch() {
    const o = st.scratchOut;
    if (!o) return `<div class="empty">Experiment in <code>${esc(files.scratch)}</code> (it uses your solution), then <strong>Run scratch</strong>.</div>`;
    return `<div class="summary-row"><strong>${esc(files.scratch)}</strong>
        <span class="chip ${o.exit_code === 0 ? "good" : "bad"}">${o.timed_out ? "timed out" : o.crashed ? "crashed" : `exit ${o.exit_code}`}</span>
        <span class="faint">${o.ms} ms</span></div>
      <div class="block-label">stdout</div><pre class="out">${esc(o.stdout) || '<span class="faint">(empty)</span>'}</pre>
      ${o.stderr ? `<div class="block-label">stderr</div><pre class="out fail">${esc(o.stderr)}</pre>` : ""}`;
  }

  // ----- actions
  function setBusy(busy) {
    st.busy = busy;
    st.busyText = "Running…";
    q("[data-run]").disabled = q("[data-submit]").disabled = q("[data-scratch]").disabled = busy || st.timer.paused;
  }

  // While a run waits (to load Python or a compiler, the first time in this browser, or to
  // compile), say so.
  const offRunner = onRunnerStatus(({ text }) => {
    if (!st.busy) return;
    st.busyText = text;
    renderResults();
  });

  async function doRun(kind) {
    if (st.busy || st.timer.paused) return;
    setBusy(true);
    st.resultsTab = "tests";
    renderResultTabs();
    renderResults();
    try {
      const r = await api("POST", `/api/sessions/${sessionId}/${kind}`, {
        code: solutionModel.getValue(), scratch: scratchModel.getValue(),
      });
      st.dirty = false;
      st.lastSaved = Date.now();
      st.lastResult = r;
      setLint(r.lint);
      if (r.unlocked && r.session) {
        st.session = r.session;
        testsModel.setValue(r.session.tests_source);  // the new level's shown tests
        syncTimer(r.session.timer);
        st.selectedLevel = Math.min(r.session.current_level, 4);
        st.interviewer = false; // the next level's statement is what you need now
        renderLevelPills();
        renderStatement();
        if (r.unlocked.new_level <= 4) {
          toast(`Level ${r.unlocked.completed} passed: Level ${r.unlocked.new_level} unlocked`, "good");
        } else {
          toast("All four levels complete!", "good");
        }
      }
    } catch (err) {
      toast(err.message, "bad");
    } finally {
      setBusy(false);
      renderSaveState();
      renderResultTabs();
      renderResults();
    }
  }

  async function doScratch() {
    if (st.busy || st.timer.paused) return;
    setBusy(true);
    st.resultsTab = "scratch";
    renderResultTabs();
    renderResults();
    try {
      st.scratchOut = await api("POST", `/api/sessions/${sessionId}/scratch`, {
        code: solutionModel.getValue(), scratch: scratchModel.getValue(),
      });
      st.dirty = false;
      st.lastSaved = Date.now();
    } catch (err) { toast(err.message, "bad"); }
    setBusy(false);
    st.resultsTab = "scratch";
    renderSaveState();
    renderResultTabs();
    renderResults();
  }

  async function endSession(ask = true) {
    if (ask && !(await confirmEnd())) return;
    try {
      const body = st.timer.paused ? undefined : { code: solutionModel.getValue(), scratch: scratchModel.getValue() };
      await interviewer.stopRecording();
      await api("POST", `/api/sessions/${sessionId}/end`, body);
      st.dirty = false;
      go(`#/review/${sessionId}`);
    } catch (err) { toast(err.message, "bad"); }
  }

  q("[data-run]").onclick = () => doRun("run");
  q("[data-submit]").onclick = () => doRun("submit");
  q("[data-scratch]").onclick = doScratch;
  q("[data-format]").onclick = () => editor.getAction("editor.action.formatDocument").run();
  q("[data-pause]").onclick = togglePause;
  q("[data-end]").onclick = () => endSession(true);

  const keyHandler = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter" && !editor.hasTextFocus()) {
      e.preventDefault();
      doRun(e.shiftKey ? "submit" : "run");
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") { e.preventDefault(); save(); }
  };
  window.addEventListener("keydown", keyHandler);

  // ----- resizable panes
  const savedBottom = storage("engjobkit-bottom-height");
  if (savedBottom) q(".code-pane").style.setProperty("--bottom-height", savedBottom);
  resizableSplit(workspace, q("[data-gutter-x]"));
  dragGutter(q("[data-gutter-y]"), (e) => {
    const pane = q(".code-pane").getBoundingClientRect();
    const px = Math.min(pane.height - 120, Math.max(80, pane.bottom - e.clientY));
    q(".code-pane").style.setProperty("--bottom-height", `${px}px`);
    storage("engjobkit-bottom-height", `${px}px`);
  });

  // ----- initial paint
  renderLevelPills();
  renderStatement();
  renderResultTabs();
  renderResults();
  renderTimer();
  applyPaused();
  runLint();
  if (!st.timer.paused) editor.focus();

  return async () => {
    await save();
    await interviewer.dispose();
    clearInterval(autosave); clearInterval(tick); clearInterval(resync); clearTimeout(lintTimer);
    window.removeEventListener("beforeunload", beforeUnload);
    window.removeEventListener("keydown", keyHandler);
    offRunner();
    coolDown();
    subs.forEach((s) => s.dispose());
    formatProvider.dispose();
    editor.dispose();
    solutionModel.dispose();
    scratchModel.dispose();
    testsModel.dispose();
  };
}

// ---------------------------------------------------------------- review
// What the AI interviewer reads: the problem as text, and how the last run went.
const questionOf = (problem, levels) => ({
  title: problem.title,
  prompt: levels.map((l) => `Level ${l.level}: ${l.title}\n${plainText(l.statement_html)}`).join("\n\n"),
});
function resultText(r) {
  if (!r) return "";
  if (r.import_error) return `${r.compile_error ? "It didn't compile" : "It failed to load"}: ${r.import_error}`;
  const levels = Object.entries(r.breakdown).sort().map(([lv, c]) =>
    `level ${lv}: shown ${c.shown_passed}/${c.shown_total}${r.kind === "submit" ? `, hidden ${c.hidden_passed}/${c.hidden_total}` : ""}`);
  const failing = (r.shown ?? []).filter((t) => !t.passed).slice(0, 3).map((t) => `Failing: ${t.name}${t.error ? ` (${t.error.trim().split("\n").at(-1)})` : ""}`);
  return [`${r.kind === "submit" ? "Submit" : "Run"}: ${levels.join("; ")}${r.timed_out ? "; timed out" : ""}`, ...failing].join("\n");
}

export async function renderReview(sessionId) {
  let data;
  try {
    data = await api("GET", `/api/sessions/${sessionId}/review`);
  } catch (err) {
    if (err.status === 409) { go(`#/session/${sessionId}`, { replace: true }); return undefined; }
    throw err;
  }
  const r = data.results;
  const ratio = (x) => x ? `${x.passed}/${x.total} tests` : "no submit";
  const stopNote = (part) => part.stopped_level
    ? `Stopped on Level ${part.stopped_level} · ${ratio(part.stopped_level_ratio)}` : "All levels complete";
  const pacingRows = r.levels.map((lv) => {
    const status = lv.completed_at == null ? '<span class="faint">not completed</span>'
      : lv.overtime ? '<span class="warn">overtime</span>'
      : lv.delta <= 0 ? '<span class="pass">ahead</span>' : '<span class="warn">behind</span>';
    return `<tr><td>Level ${lv.level}: ${esc(data.levels[lv.level - 1].title)}</td>
      <td>${fmtClock(lv.target)}</td>
      <td>${lv.completed_at == null ? "—" : fmtClock(lv.completed_at)}</td>
      <td>${lv.split == null ? "—" : fmtClock(lv.split)}</td>
      <td>${fmtDelta(lv.delta)}</td><td>${status}</td></tr>`;
  }).join("");
  const firstOver = r.levels.find((l) => l.overtime)?.level ?? null;

  $app.innerHTML = `${topnav("")}<main class="page">
    <p class="faint crumbs"><a href="#/history">← History</a> · <a href="#/problem/${esc(data.problem.id)}">Problem overview</a></p>
    <h1>${esc(data.problem.title)}</h1>
    <p class="lead">${data.mode === "strict" ? "Strict" : "Pausable"} session · ${languageLabel(data.language)} · ${fmtDate(data.started_at)}</p>
    <div class="stat-grid">
      <div class="stat"><div class="label">Timed result</div>
        <div class="value">${r.timed.levels_completed}/4 ${levelDots(r.timed.levels_completed)}</div>
        <div class="sub">${stopNote(r.timed)}</div></div>
      <div class="stat"><div class="label">Including overtime</div>
        <div class="value">${r.final.levels_completed}/4 ${levelDots(r.final.levels_completed, 4, firstOver)}</div>
        <div class="sub">${stopNote(r.final)}</div></div>
      <div class="stat"><div class="label">Time used</div>
        <div class="value">${fmtClock(Math.min(r.elapsed, r.time_limit))}</div>
        <div class="sub">${r.overtime_seconds > 0 ? `+ ${fmtClock(r.overtime_seconds)} overtime` : `of ${fmtClock(r.time_limit)}`}</div></div>
      <div class="stat"><div class="label">Pauses</div>
        <div class="value">${r.pauses.count}</div>
        <div class="sub">${r.pauses.count ? `${fmtClock(r.pauses.total_seconds)} paused` : data.mode === "strict" ? "strict mode" : "none taken"} · ${plural(r.runs, "run")} · ${plural(r.submits, "submit")}</div></div>
    </div>
    <h2 class="section-title">Pacing</h2>
    <table class="table"><tr><th>Level</th><th>Target</th><th>Passed at</th><th>Time on level</th><th>vs target</th><th></th></tr>${pacingRows}</table>
    <div class="review-tabs">
      <div class="tabs" data-review-tabs></div>
      <div data-review-panel></div>
    </div>
  </main>`;

  const tabs = [
    ["analysis", "Solution analysis"],
    ["reference", "Reference solution"],
    ["yours", "Your code"],
    ["feedback", "AI feedback"],
    ["asked", conversationTab(data.asked)],
    ["recording", "Recording"],
    ["hints", "Design hints"],
    ["statement", "Full problem"],
    ["timeline", "Timeline"],
  ];
  let current = "analysis";
  let viewer = null;
  let leave = () => {}; // what the tab being shown needs undone
  const base = `/api/sessions/${sessionId}`;
  const panel = $app.querySelector("[data-review-panel]");

  async function show(key) {
    current = key;
    if (viewer) { viewer.dispose(); viewer = null; }
    leave();
    leave = () => {};
    $app.querySelector("[data-review-tabs]").innerHTML = tabs.map(([k, label]) =>
      `<button class="tab ${k === current ? "active" : ""}" data-k="${k}">${label}</button>`).join("");
    $app.querySelectorAll("[data-k]").forEach((b) => { b.onclick = () => show(b.dataset.k); });
    if (key === "yours") {
      panel.className = "review-panel code";
      panel.innerHTML = "";
      const monaco = await loadMonaco();
      if (current !== key || !panel.isConnected) return;
      viewer = monaco.editor.create(panel, {
        value: data.code, language: MONACO_LANGUAGE[data.language], theme: "vs-dark", readOnly: true, domReadOnly: true, automaticLayout: true,
        minimap: { enabled: false }, fontSize: 13, scrollBeyondLastLine: false,
      });
      return;
    }
    panel.className = "review-panel md";
    if (key === "analysis") panel.innerHTML = data.analysis_html;
    else if (key === "hints") panel.innerHTML = data.hints_html;
    else if (key === "reference") panel.innerHTML = solutionBlock(data.references, data.language);
    else if (key === "asked") panel.innerHTML = conversationHtml(data.asked);
    else if (key === "feedback") {
      leave = showFeedback(panel, {
        track: "coding", sessionId, base, feedback: data.feedback,
        open: () => current === key && panel.isConnected,
        onSaved: (feedback) => { data.feedback = feedback; },
        context: async () => ({
          question: questionOf(data.problem, data.levels), notes: await api("GET", `${base}/interviewer`),
          code: data.code, language: data.language, hints: data.asked, elapsed: r.elapsed, limit: r.time_limit,
          result: `${r.timed.levels_completed} of 4 levels passed in time, ${r.final.levels_completed} including overtime.\n${resultText(data.submissions.at(-1))}`,
        }),
      });
    } else if (key === "recording") {
      leave = showRecordings(panel, {
        track: "coding", sessionId, title: data.problem.title, startedAt: data.started_at, open: () => current === key && panel.isConnected,
      });
    } else if (key === "statement") {
      panel.innerHTML = fullStatementHtml(data);
    } else if (key === "timeline") {
      panel.innerHTML = renderTimeline(data);
    }
  }
  show(current);
  return async () => { current = null; leave(); if (viewer) viewer.dispose(); };
}

// All four levels of a problem plus the shared conventions (review page and problem study page).
function fullStatementHtml({ conventions_html, levels }) {
  return `<details class="conventions" style="margin:0 0 18px"><summary>Conventions</summary><div class="md">${conventions_html}</div></details>`
    + levels.map((l) => `<div class="level-block"><h3>Level ${l.level}: ${esc(l.title)}</h3>${l.statement_html}</div>`).join("");
}

// ---------------------------------------------------------------- one problem: overview and study views
// #/problem/<id> offers a timed attempt first; the question is folded, and the hints and the
// solution are one (confirmed) click away.
export async function renderCodingProblem(problemId, kind) {
  if (!kind || kind === "question") return renderOverview(problemId, kind === "question");
  const data = await api("GET", `/api/problems/${encodeURIComponent(problemId)}/${kind}`);
  const { id, title, summary } = data.problem;
  $app.innerHTML = `${topnav("coding")}<main class="page">
    <p class="faint crumbs"><a href="#/problem/${esc(id)}">← ${esc(title)}</a></p>
    <h1>${esc(title)}</h1>
    <p class="lead">${esc(summary)}</p>
    <div class="review-tabs flush">
      <div class="tabs">${STUDY_VIEWS.map(([k, label]) =>
        `<a class="tab ${k === kind ? "active" : ""}" href="#/problem/${esc(id)}/${k}">${label}</a>`).join("")}</div>
      <div class="review-panel md algo-study">${kind === "hints" ? data.hints_html
        : `${data.analysis_html}<h2>Reference solution</h2>${solutionBlock(data.references)}`}</div>
    </div>
  </main>`;
  return undefined;
}

async function renderOverview(problemId, open) {
  const [{ problems }, { session: active }, { sessions }] = await Promise.all([
    api("GET", "/api/problems"), api("GET", "/api/active"), api("GET", "/api/history"),
  ]);
  const p = problems.find((x) => x.id === problemId || slugOf(x.id) === problemId);
  if (!p) throw new Error(`There's no problem called ${problemId}.`);
  const mine = sessions.filter((s) => s.problem_id === p.id);
  const inSession = active?.problem.id === p.id;
  const question = inSession ? null : await api("GET", `/api/problems/${p.id}/question`);
  $app.innerHTML = `${topnav("coding")}<main class="page">
    <p class="faint crumbs"><a href="#/coding">← Coding assessment</a></p>
    <h1>${esc(p.title)}</h1>
    <p class="lead">${esc(p.summary)}</p>
    ${inSession ? `<div class="banner"><div><strong>Session in progress</strong> · Level ${Math.min(active.current_level, 4)}</div>
      <button class="primary" data-resume>Resume</button></div>` : ""}
    <div class="overview-actions">
      <button class="primary" data-start ${active ? "disabled" : ""}>Start a timed attempt</button>
      ${inSession ? "" : `<a class="button" href="#/problem/${esc(p.id)}/hints" data-spoiler>Hints</a>
      <a class="button" href="#/problem/${esc(p.id)}/reference" data-spoiler>Solution</a>`}
    </div>
    <p class="dim">${p.attempts ? "" : "Not attempted yet. Try it cold and timed first; the solution will still be here."}</p>
    ${question ? `<details class="question" id="question" ${open ? "open" : ""}><summary>Read the question</summary>
      <div class="md">${fullStatementHtml(question)}</div></details>` : ""}
    <h2 class="section-title">Your attempts</h2>
    ${mine.length ? historyTable(mine, false) : '<p class="dim">None yet.</p>'}
  </main>`;
  $app.querySelector("[data-start]").onclick = () => startSession({ problem_id: p.id });
  $app.querySelector("[data-resume]")?.addEventListener("click", () => go(`#/session/${active.id}`));
  if (!p.attempts) guardSpoilers(p.title, "hints or solution");
  bindRows();
  return undefined;
}

function renderTimeline(data) {
  const events = [];
  for (const s of data.submissions) {
    const counts = s.breakdown[String(s.level)];
    const own = counts
      ? `L${s.level}: shown ${counts.shown_passed}/${counts.shown_total}` + (s.kind === "submit" ? `, hidden ${counts.hidden_passed}/${counts.hidden_total}` : "")
      : "";
    events.push({ t: s.elapsed, html: `<td>${s.kind === "submit" ? "<strong>Submit</strong>" : "Run"}</td><td>${own}</td>
      <td class="${s.all_passed ? "pass" : "fail"}">${s.all_passed ? "all passed" : "failing"}</td><td>${s.lint_count} lint</td>` });
  }
  for (const p of data.pauses) {
    const dur = (p.ended_at ?? p.started_at) - p.started_at;
    events.push({ t: p.start_elapsed, html: `<td class="warn">Pause</td><td>${fmtClock(dur)}</td><td></td><td></td>` });
  }
  for (const lv of data.results.levels) {
    if (lv.completed_at != null) {
      events.push({ t: lv.completed_at + 0.001, html: `<td class="pass"><strong>Level ${lv.level} passed</strong></td><td></td><td>${lv.overtime ? '<span class="warn">overtime</span>' : ""}</td><td></td>` });
    }
  }
  events.sort((a, b) => a.t - b.t);
  if (!events.length) return '<p class="dim">No runs or submits in this session.</p>';
  return `<table class="table"><tr><th>At</th><th>Event</th><th>Detail</th><th>Result</th><th>Lint</th></tr>
    ${events.map((e) => `<tr><td class="mono">${fmtClock(e.t)}</td>${e.html}</tr>`).join("")}</table>`;
}

// ---------------------------------------------------------------- history (a section of the History page)
function historyTable(sessions, withProblem = true) {
  const rows = sessions.map((s) => {
    const active = s.status === "active";
    const href = active ? `#/session/${s.id}` : `#/review/${s.id}`;
    const over = s.elapsed > s.time_limit ? ` <span class="warn">+${fmtClock(s.elapsed - s.time_limit)}</span>` : "";
    return `<tr ${rowLink(href)}>
      <td><a href="${href}">${fmtDate(s.started_at)}</a></td>
      ${withProblem ? `<td>${esc(s.problem_title)}</td>` : ""}
      <td>${languageLabel(s.language)}</td>
      <td>${s.mode}</td>
      <td>${active ? '<span class="chip">in progress</span>' : `${levelDots(s.timed_levels)} ${s.timed_levels}/4`}</td>
      <td>${active ? "—" : `${s.final_levels}/4`}</td>
      <td>${fmtClock(Math.min(s.elapsed, s.time_limit))}${over}</td>
      <td>${s.pauses.count ? `${s.pauses.count} (${fmtClock(s.pauses.total_seconds)})` : "—"}</td>
    </tr>`;
  }).join("");
  return `<table class="table"><tr><th>Date</th>${withProblem ? "<th>Problem</th>" : ""}<th>Language</th><th>Mode</th><th>Timed levels</th><th>Incl. overtime</th><th>Time</th><th>Pauses</th></tr>${rows}</table>`;
}

export async function codingHistoryTable() {
  const { sessions } = await api("GET", "/api/history");
  return sessions.length ? historyTable(sessions)
    : '<p class="dim">No coding attempts yet. <a href="#/coding">Start one</a>.</p>';
}
