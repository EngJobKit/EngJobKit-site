// System design practice: the question list, the 45-minute session (one whiteboard, the AI
// interviewer, sound recording; the round isn't split into steps), the review (your board, the
// conversation, your recordings, the interviewer's feedback, the reference design, a self-check),
// each question's own page, the study pages and the framework guide. Pages return their cleanup,
// if they need one.

import {
  $app, api, bindRows, esc, fmtClock, go, plural, fmtDate, rowLink, storage, toast, modal, chooseMode,
  confirmSpoil, guardSpoilers, topnav, resizableSplit,
} from "./common.js";
import { createWhiteboard, renderBoardSvg } from "./whiteboard.js";
import {
  aiRow, bindAiRow, conversationHtml, conversationTab, createInterviewer, interviewPaneHtml,
  personaCounts, recordButtonHtml, showFeedback, showRecordings,
} from "./interview.js";
import { foundationsSection } from "./learn.js";
import { slugOf } from "./routes.js";

const MINUTES = 45;
const timerLabel = (t) => (t.paused ? "paused" : t.overtime ? "overtime" : `${fmtClock(t.remaining)} left`);
const scoreText = (score) => (score ? `${score.done}/${score.total}` : "not reviewed");

function confirmEnd() {
  return modal({
    title: "End this session?",
    body: "<p>Your board locks, and the reference design and self-review unlock.</p>",
    actions: [{ label: "Keep working", value: false, kind: "ghost" }, { label: "End & review", value: true, kind: "primary" }],
  });
}

// ---------------------------------------------------------------- home page card
export async function designTrackCard() {
  const [{ questions, time_limit: limit }, { session: active }] = await Promise.all([
    api("GET", "/api/design/questions"), api("GET", "/api/design/active"),
  ]);
  const attempts = questions.reduce((sum, q) => sum + q.attempts, 0);
  const status = active
    ? `<span class="chip good">In progress: ${esc(active.question.title)} · ${timerLabel(active.timer)}</span>`
    : `<span class="faint">${attempts ? `${plural(attempts, "attempt")} so far` : "No attempts yet"}</span>`;
  return `<a class="track-card" href="#/design">
    <div class="track-head"><span class="track-mark design">◇</span><h2>System design</h2></div>
    <p>One open-ended question on a whiteboard. An AI interviewer asks and answers, then grades
      you against a reference design.</p>
    <ul class="track-facts"><li>${plural(questions.length, "question")}</li><li>${limit / 60} min</li><li>self-reviewed</li></ul>
    <div class="track-foot">${status}<span class="track-cta">Open →</span></div>
  </a>`;
}

async function startSession(body) {
  const mode = await chooseMode(MINUTES, "the question and the whiteboard");
  if (!mode) return;
  try {
    const s = await api("POST", "/api/design/sessions", { ...body, mode });
    go(`#/design/session/${s.id}`);
  } catch (err) { toast(err.message, "bad"); }
}

// ---------------------------------------------------------------- question list
export async function renderDesignHome() {
  const [{ questions }, { session: active }, foundations] = await Promise.all([
    api("GET", "/api/design/questions"), api("GET", "/api/design/active"),
    foundationsSection("design", "Networking and APIs, data, the building blocks, and reliability."),
  ]);
  const preferUnseen = storage("engjobkit-design-prefer-unseen") !== "0";

  const banner = active ? `<div class="banner">
      <div><strong>Session in progress:</strong> ${esc(active.question.title)} · ${active.mode} ·
        <span class="mono">${timerLabel(active.timer)}</span></div>
      <div style="display:flex;gap:8px"><button class="primary" data-resume>Resume</button>
        <button class="danger" data-end-active>End session</button></div>
    </div>` : "";

  const cards = questions.map((q) => {
    const inSession = active && active.question.id === q.id;
    const lock = inSession ? 'disabled title="Locked during a session on this question"' : "";
    return `<article class="problem-card">
      <span class="num">QUESTION ${q.number}</span>
      <h3><a href="#/design/question/${esc(q.id)}">${esc(q.title)}</a></h3>
      <p>${esc(q.prompt)}</p>
      <div class="study-links">
        <button class="small" data-study="hints" data-qid="${esc(q.id)}" ${lock}>Hints</button>
        <button class="small" data-study="reference" data-qid="${esc(q.id)}" ${lock}>Reference design</button>
      </div>
      <div class="meta">
        <span class="dim" style="font-size:12px">${q.attempts ? `${plural(q.attempts, "attempt")} · best ${scoreText(q.best)}` : "Not attempted"}</span>
        <button class="primary small" data-start="${esc(q.id)}" ${active ? "disabled" : ""}>Start</button>
      </div>
    </article>`;
  }).join("");

  $app.innerHTML = `${topnav("design")}<main class="page">
    <h1>System design practice</h1>
    <p class="lead">One deliberately vague question, ${MINUTES} minutes. Set the scope and design it on a
      whiteboard, then compare with a reference design and tick off what you covered.</p>
    <p class="faint" style="margin:-8px 0 0"><a href="#/design/framework">Framework guide →</a>
      how to pace the round and what interviewers grade.</p>
    ${banner}
    ${foundations}
    ${aiRow(`During a session, <strong>Strict</strong> answers yes or no, <strong>Helpful</strong> gives a
      few sentences, and <strong>Probing</strong> asks the follow-ups and pushes back. Afterwards it grades your board.`)}
    <h2 class="section-title">Questions</h2>
    <div class="random-row">
      <button data-random ${active ? "disabled" : ""}>🎲 Random question</button>
      <label><input type="checkbox" data-unseen ${preferUnseen ? "checked" : ""}> Prefer questions I haven't tried</label>
    </div>
    <div class="problem-grid">${cards || '<p class="dim">No questions found in <code>designs/</code>.</p>'}</div>
  </main>`;

  const unseenBox = $app.querySelector("[data-unseen]");
  unseenBox.addEventListener("change", () => storage("engjobkit-design-prefer-unseen", unseenBox.checked ? "1" : "0"));
  bindAiRow();

  const start = (questionId) => startSession({ question_id: questionId, prefer_unseen: unseenBox.checked });
  $app.querySelectorAll("[data-start]").forEach((b) => b.addEventListener("click", () => start(b.dataset.start)));
  $app.querySelector("[data-random]").addEventListener("click", () => start(null));
  $app.querySelectorAll("[data-study]").forEach((b) => b.addEventListener("click", async () => {
    const q = questions.find((x) => x.id === b.dataset.qid);
    if (!q.attempts && !(await confirmSpoil(q.title, "hints or reference design"))) return;
    go(`#/design/question/${q.id}/${b.dataset.study}`);
  }));
  $app.querySelector("[data-resume]")?.addEventListener("click", () => go(`#/design/session/${active.id}`));
  $app.querySelector("[data-end-active]")?.addEventListener("click", async () => {
    if (!(await confirmEnd())) return;
    await api("POST", `/api/design/sessions/${active.id}/end`);
    go(`#/design/review/${active.id}`);
  });
}

// ---------------------------------------------------------------- session
export async function renderDesignSession(sessionId) {
  let session;
  try {
    session = await api("GET", `/api/design/sessions/${sessionId}`);
  } catch (err) {
    if (err.status === 410) { go(`#/design/review/${sessionId}`, { replace: true }); return undefined; }
    throw err;
  }
  const st = {
    s: session,
    timer: { ...session.timer, syncedAt: performance.now() },
    dirty: false,
    lastSaved: null,
    timeUpShown: storage(`engjobkit-design-timeup-${sessionId}`) === "1",
  };

  $app.innerHTML = `<div class="session design-session">
    <div class="session-bar">
      <a href="#/design" class="ghost" title="Back to questions" style="color:var(--text-dim)">←</a>
      <span class="title">${esc(session.question.title)}</span>
      <span class="mode-badge">${session.mode}</span>
      <span class="spacer"></span>
      <span class="save-state" data-save-state></span>
      ${recordButtonHtml()}
      <span class="timer" data-timer>--:--</span>
      <button data-pause class="${session.mode === "pausable" ? "" : "hidden"}">Pause</button>
      <button data-end class="danger">End session</button>
    </div>
    <div class="workspace" data-workspace>
      <section class="statement-pane side-pane" data-blur>
        <div class="prompt-card">
          <span class="num">QUESTION ${session.question.number}</span>
          <h2>${esc(session.question.title)}</h2>
          <p>${esc(session.question.prompt)}</p>
        </div>
        <h3 class="ask-title">AI interviewer</h3>
        ${interviewPaneHtml()}
      </section>
      <div class="gutter" data-gutter-x></div>
      <section class="board-pane" data-blur><div class="board-host" data-board-host></div></section>
    </div>
  </div>`;
  const q = (sel) => $app.querySelector(sel);
  const workspace = q("[data-workspace]");

  // ----- the whiteboard
  const markDirty = () => { st.dirty = true; renderSaveState(); };
  const board = createWhiteboard(q("[data-board-host]"), session.board, { onChange: markDirty });
  const work = () => ({ board: board.getModel() });

  // ----- saving
  function renderSaveState() {
    const el = q("[data-save-state]");
    if (el) el.textContent = st.dirty ? "Unsaved…" : st.lastSaved ? "Saved" : "";
  }
  async function save() {
    if (!st.dirty || st.timer.paused) return;
    st.dirty = false;
    try {
      const res = await api("PUT", `/api/design/sessions/${sessionId}/board`, work());
      st.lastSaved = Date.now();
      if (res?.timer) syncTimer(res.timer);
    } catch (err) {
      st.dirty = true;
      if (err.status !== 409) toast(`Autosave failed: ${err.message}`, "bad");
    }
    renderSaveState();
  }
  const autosave = setInterval(save, 3000);
  const beforeUnload = (e) => {
    save();
    if (interviewer.recording()) { e.preventDefault(); e.returnValue = ""; }
  };
  window.addEventListener("beforeunload", beforeUnload);

  // ----- the interviewer, and recording
  const interviewer = createInterviewer({
    track: "design",
    sessionId,
    base: `/api/design/sessions/${sessionId}`,
    asked: session.asked,
    context: () => ({ question: st.s.question, board: board.getModel() }),
    clock: () => ({ elapsed: currentElapsed(), limit: st.timer.limit, paused: Boolean(st.timer.paused) }),
    pause: async () => {
      if (session.mode === "pausable" && !st.timer.paused && currentElapsed() < st.timer.limit) await setPaused(true);
    },
    onAsked: (hint, { unasked }) => { if (unasked) toast("The interviewer has a question for you."); },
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
      if (!st.timeUpShown) { st.timeUpShown = true; storage(`engjobkit-design-timeup-${sessionId}`, "1"); showTimeUp(); }
    } else {
      if (remaining <= 300) el.classList.add("critical");
      else if (remaining <= 600) el.classList.add("low");
      el.textContent = fmtClock(remaining);
    }
    el.title = `Elapsed ${fmtClock(elapsed)} of ${fmtClock(st.timer.limit)}`;
    const pauseBtn = q("[data-pause]");
    pauseBtn.textContent = st.timer.paused ? "Resume" : "Pause";
    pauseBtn.disabled = !st.timer.paused && remaining <= 0;
    interviewer.tick();
  }
  const tick = setInterval(renderTimer, 250);
  const resync = setInterval(async () => {
    try { syncTimer(await api("GET", `/api/design/sessions/${sessionId}/timer`)); } catch { /* offline */ }
  }, 15000);

  async function showTimeUp() {
    const choice = await modal({
      title: "⏰ Time's up",
      body: "<p>A real interview ends here. Keep going in overtime, or end and review.</p>",
      actions: [{ label: "Keep going (overtime)", value: "keep", kind: "ghost" }, { label: "End & review", value: "end", kind: "primary" }],
    });
    if (choice === "end") await endSession(false);
  }

  // ----- pausing
  function applyPaused() {
    const paused = st.timer.paused;
    $app.querySelectorAll("[data-blur]").forEach((el) => el.classList.toggle("blurred", paused));
    board.setReadOnly(paused);
    interviewer.paused(paused);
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
  }
  async function setPaused(paused) {
    if (paused === Boolean(st.timer.paused)) return;
    try {
      if (paused) await save();
      syncTimer(await api("POST", `/api/design/sessions/${sessionId}/${paused ? "pause" : "resume"}`));
      applyPaused();
    } catch (err) { toast(err.message, "bad"); }
  }
  const togglePause = () => setPaused(!st.timer.paused);

  async function endSession(askFirst = true) {
    if (askFirst && !(await confirmEnd())) return;
    try {
      await interviewer.stopRecording();
      await api("POST", `/api/design/sessions/${sessionId}/end`, st.timer.paused ? undefined : work());
      st.dirty = false;
      go(`#/design/review/${sessionId}`);
    } catch (err) { toast(err.message, "bad"); }
  }

  q("[data-pause]").onclick = togglePause;
  q("[data-end]").onclick = () => endSession(true);
  const keyHandler = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") { e.preventDefault(); save(); }
  };
  window.addEventListener("keydown", keyHandler);
  resizableSplit(workspace, q("[data-gutter-x]"));

  renderTimer();
  applyPaused();
  if (!st.timer.paused) board.focus();

  return async () => {
    await save();
    await interviewer.dispose();
    clearInterval(autosave); clearInterval(tick); clearInterval(resync);
    window.removeEventListener("beforeunload", beforeUnload);
    window.removeEventListener("keydown", keyHandler);
    board.dispose();
  };
}

// ---------------------------------------------------------------- review
// The foundations links are grouped by page, in the order the question lists them.
function hintsHtml(hints) {
  const byPage = new Map();
  for (const f of hints.foundations ?? []) {
    if (!byPage.has(f.page_title)) byPage.set(f.page_title, []);
    byPage.get(f.page_title).push(`<a class="chip link" href="${esc(f.href)}">${esc(f.title)}</a>`);
  }
  const groups = [...byPage].map(([page, chips]) => `<div class="foundation-group">
    <span class="faint">${esc(page)}</span> ${chips.join(" ")}</div>`).join("");
  return `<div class="callout info hint-box"><div><strong>The hard part:</strong> ${esc(hints.hard_part)}</div>
    <div><strong>Building blocks it tests:</strong> ${hints.building_blocks.map((b) => `<span class="chip">${esc(b)}</span>`).join(" ")}</div>
    ${groups ? `<div><strong>Foundations to review</strong> (the reference design links to them too)${groups}</div>` : ""}</div>`;
}

// Sessions from before the whiteboard kept notes per step: [{title, text}].
function notesHtml(notes) {
  if (!notes?.length) return "";
  return `<h3>Your notes</h3>${notes.map((n) => `<div class="notes-block"><h4>${esc(n.title)}</h4>
    <pre>${esc(n.text)}</pre></div>`).join("")}`;
}

// The board at full size, over the page; click or Esc closes it.
function showBoardFull(svg) {
  const wrap = document.createElement("div");
  wrap.className = "board-full";
  wrap.tabIndex = -1;
  wrap.innerHTML = `<div class="board-full-bar"><span>Your board</span><button class="small" data-close>Close</button></div>
    <div class="board-full-body">${svg.replace('style="max-width:100%;height:auto"', "")}</div>`;
  const close = () => wrap.remove();
  wrap.querySelector("[data-close]").onclick = close;
  wrap.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
  document.body.appendChild(wrap);
  wrap.focus();
}

export async function renderDesignReview(sessionId) {
  let data;
  try {
    data = await api("GET", `/api/design/sessions/${sessionId}/review`);
  } catch (err) {
    if (err.status === 409) { go(`#/design/session/${sessionId}`, { replace: true }); return undefined; }
    throw err;
  }
  const r = data.results;
  const hints = data.asked;

  $app.innerHTML = `${topnav("")}<main class="page">
    <p class="faint crumbs"><a href="#/history">← History</a> · <a href="#/design/question/${esc(data.question.id)}">Question overview</a></p>
    <h1>${esc(data.question.title)}</h1>
    <p class="lead">${data.mode === "strict" ? "Strict" : "Pausable"} system design session · ${fmtDate(data.started_at)}</p>
    <div class="stat-grid">
      <div class="stat"><div class="label">Time used</div>
        <div class="value">${fmtClock(Math.min(r.elapsed, r.time_limit))}</div>
        <div class="sub">${r.overtime_seconds > 0 ? `+ ${fmtClock(r.overtime_seconds)} overtime` : `of ${fmtClock(r.time_limit)}`}</div></div>
      <div class="stat"><div class="label">Self-review</div>
        <div class="value" data-score>${scoreText(data.score)}</div>
        <div class="sub" data-score-sub></div></div>
      <div class="stat"><div class="label">Interviewer</div>
        <div class="value">${hints.length}</div>
        <div class="sub">${personaCounts(hints)}</div></div>
      <div class="stat"><div class="label">Pauses</div>
        <div class="value">${r.pauses.count}</div>
        <div class="sub">${r.pauses.count ? `${fmtClock(r.pauses.total_seconds)} paused` : data.mode === "strict" ? "strict mode" : "none taken"}</div></div>
    </div>
    <div class="review-tabs">
      <div class="tabs" data-review-tabs></div>
      <div class="review-panel" data-review-panel></div>
    </div>
  </main>`;

  let picked = data.assessment ?? { checklist: [], key_points: [] };
  const renderScore = (score) => {
    $app.querySelector("[data-score]").textContent = scoreText(score);
    $app.querySelector("[data-score-sub]").textContent = score
      ? `${score.key_points}/${data.key_points.length} key points · ${score.checklist}/${data.checklist.length} checklist`
      : "tick the Self-review tab";
  };
  renderScore(data.score);

  const checks = (items, group) => `<ul class="checks">${items.map((text, i) => `<li><label>
      <input type="checkbox" data-group="${group}" data-i="${i}" ${picked[group].includes(i) ? "checked" : ""}>
      <span>${esc(text)}</span></label></li>`).join("")}</ul>`;

  const tabs = [
    ["assess", "Self-review"],
    ["feedback", "AI feedback"],
    ["board", "Your board"],
    ["hints", conversationTab(hints)],
    ["recording", "Recording"],
    ["reference", "Reference design"],
  ];
  let current = "assess";
  const panel = $app.querySelector("[data-review-panel]");
  let leave = () => {}; // what the tab being shown needs undone
  const boardSvg = renderBoardSvg(data.board);
  function show(key) {
    current = key;
    leave();
    leave = () => {};
    $app.querySelector("[data-review-tabs]").innerHTML = tabs.map(([k, label]) =>
      `<button class="tab ${k === current ? "active" : ""}" data-k="${k}">${label}</button>`).join("");
    $app.querySelectorAll("[data-k]").forEach((b) => { b.onclick = () => show(b.dataset.k); });
    panel.className = "review-panel";
    if (key === "assess") {
      panel.innerHTML = `<p class="dim" style="margin-top:0">Grade yourself: tick only what your board shows.
        Ticks save as you go.</p>
        <div class="assess-grid">
          <section><h3>Key points for this question</h3>${checks(data.key_points, "key_points")}</section>
          <section><h3>Framework checklist</h3>${checks(data.checklist, "checklist")}</section>
        </div>`;
      panel.querySelectorAll("input[type=checkbox]").forEach((box) => {
        box.onchange = async () => {
          const group = box.dataset.group, i = Number(box.dataset.i);
          const set = new Set(picked[group]);
          if (box.checked) set.add(i); else set.delete(i);
          const next = { ...picked, [group]: [...set] };
          try {
            const res = await api("PUT", `/api/design/sessions/${sessionId}/assessment`, next);
            picked = res.assessment;
            renderScore(res.score);
          } catch (err) { box.checked = !box.checked; toast(err.message, "bad"); }
        };
      });
    } else if (key === "board") {
      const notes = notesHtml(data.notes);
      panel.innerHTML = boardSvg
        ? `<div style="margin:0 0 8px"><button class="small" data-full>Full size</button></div>
          <div class="board-view" data-full-view title="Open at full size">${boardSvg}</div>${notes}`
        : notes || '<p class="dim">You didn\'t use the whiteboard in this session.</p>';
      panel.querySelectorAll("[data-full], [data-full-view]").forEach((el) => { el.onclick = () => showBoardFull(boardSvg); });
    } else if (key === "hints") {
      panel.innerHTML = conversationHtml(hints);
    } else if (key === "feedback") {
      leave = showFeedback(panel, {
        track: "design", sessionId, base: `/api/design/sessions/${sessionId}`, feedback: data.feedback,
        open: () => current === key,
        onSaved: (feedback) => { data.feedback = feedback; },
        context: () => ({
          question: data.question, elapsed: r.elapsed, limit: r.time_limit, board: data.board, hints,
          notes: { ...data.hints, key_points: data.key_points, reference_md: data.reference_md },
        }),
      });
    } else if (key === "recording") {
      leave = showRecordings(panel, {
        track: "design", sessionId, title: data.question.title, startedAt: data.started_at, open: () => current === key,
      });
    } else {
      panel.className = "review-panel md";
      panel.innerHTML = hintsHtml(data.hints) + data.reference_html;
    }
  }
  show(current);
  return async () => { current = null; leave(); };
}

// ---------------------------------------------------------------- one question: overview and study views
const STUDY_VIEWS = [["hints", "Hints"], ["reference", "Reference design"]];

async function renderOverview(questionId) {
  const [{ questions }, { session: active }, { sessions }] = await Promise.all([
    api("GET", "/api/design/questions"), api("GET", "/api/design/active"), api("GET", "/api/design/history"),
  ]);
  const q = questions.find((x) => x.id === questionId || slugOf(x.id) === questionId);
  if (!q) throw new Error(`There's no question called ${questionId}.`);
  const mine = sessions.filter((s) => s.question_id === q.id);
  const inSession = active?.question.id === q.id;
  $app.innerHTML = `${topnav("design")}<main class="page">
    <p class="faint crumbs"><a href="#/design">← System design</a></p>
    <h1>${esc(q.title)}</h1>
    <p class="lead">${esc(q.prompt)}</p>
    ${inSession ? `<div class="banner"><div><strong>Session in progress</strong> ·
      <span class="mono">${timerLabel(active.timer)}</span></div><button class="primary" data-resume>Resume</button></div>` : ""}
    <div class="overview-actions">
      <button class="primary" data-start ${active ? "disabled" : ""}>Start a timed attempt</button>
      ${inSession ? "" : STUDY_VIEWS.map(([view, label]) => `<a class="button" href="#/design/question/${esc(q.id)}/${view}" data-spoiler>${label}</a>`).join("")}
    </div>
    <p class="dim">${q.attempts ? "" : "Not attempted yet. Try it cold and timed first; the reference design will still be here."}</p>
    <h2 class="section-title">Your attempts</h2>
    ${mine.length ? historyTable(mine) : '<p class="dim">None yet.</p>'}
  </main>`;
  $app.querySelector("[data-start]").onclick = () => startSession({ question_id: q.id });
  $app.querySelector("[data-resume]")?.addEventListener("click", () => go(`#/design/session/${active.id}`));
  if (!q.attempts) guardSpoilers(q.title, "hints or reference design");
  bindRows();
}

export async function renderDesignQuestion(questionId, kind) {
  if (!kind) return renderOverview(questionId);
  const data = await api("GET", `/api/design/questions/${encodeURIComponent(questionId)}/${kind}`);
  const { id } = data.question;
  $app.innerHTML = `${topnav("design")}<main class="page">
    <p class="faint crumbs"><a href="#/design/question/${esc(id)}">← ${esc(data.question.title)}</a></p>
    <h1>${esc(data.question.title)}</h1>
    <p class="lead">${esc(data.question.prompt)}</p>
    <div class="review-tabs flush">
      <div class="tabs">${STUDY_VIEWS.map(([k, label]) =>
        `<a class="tab ${k === kind ? "active" : ""}" href="#/design/question/${esc(id)}/${k}">${label}</a>`).join("")}</div>
      <div class="review-panel md algo-study">${kind === "hints"
        ? `${hintsHtml(data.hints)}<p class="dim">These say where the difficulty is, not how to solve it.</p>`
        : `${data.reference_html}<h3>What a strong answer covers</h3>
            <ul>${data.key_points.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>`}</div>
    </div>
  </main>`;
  return undefined;
}

// ---------------------------------------------------------------- framework guide
export async function renderFramework() {
  const fw = await api("GET", "/api/design/framework");
  $app.innerHTML = `${topnav("design")}<main class="page guide">
    <p class="faint crumbs"><a href="#/design">← System design</a></p>
    <h1>The ${fw.time_limit / 60}-minute framework</h1>
    <div class="md">${fw.guide_html}</div>
    <h2 class="section-title">One-page checklist</h2>
    <p class="dim">The same list you tick on each review page.</p>
    <ul class="checks static">${fw.checklist.map((c) => `<li>${esc(c)}</li>`).join("")}</ul>
    ${fw.walkthrough_html ? `<details class="walkthrough"><summary>Worked walkthrough: a vacation-rental booking system
      <span class="faint">(spoils the booking question)</span></summary><div class="md">${fw.walkthrough_html}</div></details>` : ""}
  </main>`;
  return undefined;
}

// ---------------------------------------------------------------- history (a section of the History page)
function historyTable(sessions) {
  const rows = sessions.map((s) => {
    const href = s.status === "active" ? `#/design/session/${s.id}` : `#/design/review/${s.id}`;
    const over = s.elapsed > s.time_limit ? ` <span class="warn">+${fmtClock(s.elapsed - s.time_limit)}</span>` : "";
    return `<tr ${rowLink(href)}>
      <td><a href="${href}">${fmtDate(s.started_at)}</a></td>
      <td>${esc(s.question_title)}</td>
      <td>${s.mode}</td>
      <td>${s.status === "active" ? '<span class="chip">in progress</span>' : scoreText(s.score)}</td>
      <td>${s.asked || "—"}</td>
      <td>${fmtClock(Math.min(s.elapsed, s.time_limit))}${over}</td>
      <td>${s.pauses.count ? `${s.pauses.count} (${fmtClock(s.pauses.total_seconds)})` : "—"}</td>
    </tr>`;
  }).join("");
  return `<table class="table"><tr><th>Date</th><th>Question</th><th>Mode</th><th>Self-review</th><th>Interviewer</th><th>Time</th><th>Pauses</th></tr>${rows}</table>`;
}

export async function designHistoryTable() {
  const { sessions } = await api("GET", "/api/design/history");
  return sessions.length ? historyTable(sessions)
    : '<p class="dim">No system design attempts yet. <a href="#/design">Start one</a>.</p>';
}
