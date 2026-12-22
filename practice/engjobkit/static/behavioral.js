// Behavioral practice: the question list, the timed answer (one question, or a round of several)
// with an interviewer who follows up, the review (what a good answer covers, an example, feedback),
// each question's own page, and your story bank. Pages return their cleanup, if they need one.

import {
  $app, api, bindRows, chooseMode, esc, fmtClock, fmtDate, go, modal, plural, resizableSplit,
  rowLink, storage, toast, topnav,
} from "./common.js";
import {
  aiRow, bindAiRow, conversationHtml, conversationTab, createInterviewer, interviewPaneHtml,
  personaCounts, recordButtonHtml, showFeedback, showRecordings,
} from "./interview.js";
import { storiesFromMarkdown } from "./stories.js";

const PARTS = [["situation", "Situation"], ["task", "Task"], ["action", "Action"], ["result", "Result"]];
const timerLabel = (t) => (t.paused ? "paused" : t.overtime ? "overtime" : `${fmtClock(t.remaining)} left`);
const items = (list) => list.map((x) => `<li>${esc(x)}</li>`).join("");
const themeChips = (themes) => themes.map((t) => `<span class="chip">${esc(t)}</span>`).join(" ");
const sessionTitle = (questions) => (questions.length > 1 ? `Round of ${questions.length}` : questions[0].title);

async function startSession(body, minutes) {
  const mode = await chooseMode(minutes, body.question_id ? "the question" : "the first question");
  if (!mode) return;
  try {
    const s = await api("POST", "/api/behavioral/sessions", { ...body, mode });
    go(`#/behavioral/session/${s.id}`);
  } catch (err) { toast(err.message, "bad"); }
}

function confirmEnd() {
  return modal({
    title: "End this session?",
    body: "<p>Your answers lock, and what the interviewer listens for opens.</p>",
    actions: [{ label: "Keep going", value: false, kind: "ghost" }, { label: "End & review", value: true, kind: "primary" }],
  });
}

// ---------------------------------------------------------------- front page card
export async function behavioralTrackCard() {
  const [{ questions, minutes }, { session: active }, { sessions }] = await Promise.all([
    api("GET", "/api/behavioral/questions"), api("GET", "/api/behavioral/active"), api("GET", "/api/behavioral/history"),
  ]);
  const status = active
    ? `<span class="chip good">In progress: ${esc(sessionTitle(active.questions))} · ${timerLabel(active.timer)}</span>`
    : `<span class="faint">${sessions.length ? `${plural(sessions.length, "session")} so far` : "No attempts yet"}</span>`;
  return `<a class="track-card" href="#/behavioral">
    <div class="track-head"><span class="track-mark behavioral">“ ”</span><h2>Behavioral</h2></div>
    <p>The questions about you: answer out loud or in writing, take follow-ups, and keep your
      stories ready.</p>
    <ul class="track-facts"><li>${plural(questions.length, "question")}</li><li>${minutes} min each</li><li>story bank</li></ul>
    <div class="track-foot">${status}<span class="track-cta">Open →</span></div>
  </a>`;
}

// ---------------------------------------------------------------- question list and story bank
export async function renderBehavioralHome() {
  const [{ questions, themes, minutes, round }, { session: active }, { items: stories }] = await Promise.all([
    api("GET", "/api/behavioral/questions"), api("GET", "/api/behavioral/active"), api("GET", "/api/stories"),
  ]);
  const preferUnseen = storage("engjobkit-behavioral-prefer-unseen") !== "0";
  const banner = active ? `<div class="banner">
      <div><strong>Session in progress:</strong> ${esc(sessionTitle(active.questions))} · ${active.mode} ·
        <span class="mono">${timerLabel(active.timer)}</span></div>
      <div style="display:flex;gap:8px"><button class="primary" data-resume>Resume</button>
        <button class="danger" data-end-active>End session</button></div>
    </div>` : "";
  const cards = questions.map((q) => {
    const inSession = active?.questions.some((x) => x.id === q.id);
    const best = q.best == null ? "" : ` · best ${q.best}/${q.points} points`;
    return `<article class="problem-card">
      <span class="num">${esc(q.theme).toUpperCase()}</span>
      <h3><a href="#/behavioral/question/${esc(q.id)}">${esc(q.title)}</a></h3>
      <p>${esc(q.prompt)}</p>
      <div class="meta">
        <span class="dim" style="font-size:12px">${inSession ? "In your running session" : q.attempts ? `${plural(q.attempts, "attempt")}${best}` : "Not attempted"}</span>
        <button class="primary small" data-start="${esc(q.id)}" ${active ? "disabled" : ""}>Start</button>
      </div>
    </article>`;
  }).join("");

  $app.innerHTML = `${topnav("behavioral")}<main class="page">
    <h1>Behavioral interview practice</h1>
    <p class="lead">Answer out loud or in writing, take follow-up questions, then check your answer against
      what interviewers listen for. <a href="#/behavioral/guide">Read the guide →</a></p>
    ${banner}
    <div class="random-row">
      <button class="primary" data-round ${active ? "disabled" : ""}>Start a round of ${round}</button>
      <span class="faint">${plural(round, "question")} on different themes · ${round * minutes} min</span>
      <label><input type="checkbox" data-unseen ${preferUnseen ? "checked" : ""}> Prefer questions I haven't tried</label>
    </div>
    <h2 class="section-title" id="stories">Your story bank</h2>
    <div data-stories></div>
    <h2 class="section-title">Questions</h2>
    <div class="problem-grid">${cards || '<p class="dim">No questions yet.</p>'}</div>
    ${aiRow(`<strong>Probing</strong> digs into your answer the way a real interviewer does. Without an API key,
      you get each question's prepared follow-ups instead.`)}
  </main>`;

  bindAiRow();
  const unseenBox = $app.querySelector("[data-unseen]");
  unseenBox.addEventListener("change", () => storage("engjobkit-behavioral-prefer-unseen", unseenBox.checked ? "1" : "0"));
  $app.querySelector("[data-round]").onclick = () => startSession({ prefer_unseen: unseenBox.checked }, round * minutes);
  $app.querySelectorAll("[data-start]").forEach((b) => { b.onclick = () => startSession({ question_id: b.dataset.start }, minutes); });
  $app.querySelector("[data-resume]")?.addEventListener("click", () => go(`#/behavioral/session/${active.id}`));
  $app.querySelector("[data-end-active]")?.addEventListener("click", async () => {
    if (!(await confirmEnd())) return;
    await api("POST", `/api/behavioral/sessions/${active.id}/end`);
    go(`#/behavioral/review/${active.id}`);
  });
  showStories($app.querySelector("[data-stories]"), themes, stories);
}

// ---------------------------------------------------------------- the story bank
function storyHtml(s) {
  const parts = PARTS.filter(([key]) => s[key]).map(([key, label]) => `<dt>${label}</dt><dd>${esc(s[key])}</dd>`).join("");
  return `<details class="story"><summary><strong>${esc(s.title)}</strong> ${themeChips(s.themes)}</summary>
    ${parts ? `<dl>${parts}</dl>` : '<p class="dim">Only a title so far. Edit it to fill in the four parts.</p>'}
    <div class="story-actions"><button class="small" data-edit="${s.id}">Edit</button>
      <button class="small danger" data-delete="${s.id}">Delete</button></div></details>`;
}

function showStories(root, themes, stories) {
  const uncovered = themes.filter((t) => !stories.some((s) => s.themes.includes(t)));
  root.innerHTML = `<p class="dim">Six to eight true stories cover most questions. They stay in this browser, and in your history export.</p>
    ${stories.map(storyHtml).join("")}
    ${stories.length ? `<p class="${uncovered.length ? "dim" : "pass"}">${uncovered.length
      ? `No story yet for: ${uncovered.map(esc).join(", ")}.` : "✓ You have a story for every theme."}</p>` : ""}
    <div class="random-row">
      <button data-add>Add a story</button>
      <button data-import>Import from a file…</button>
      <input type="file" accept=".md,.markdown,.txt,text/markdown,text/plain" data-file hidden>
      <span class="faint">Takes the behavioral-stories.md the <a href="../jobs/#/skills">career-record skill</a> writes.</span>
    </div>`;
  const refresh = async () => { if (root.isConnected) showStories(root, themes, (await api("GET", "/api/stories")).items); };
  root.querySelector("[data-add]").onclick = async () => { if (await editStory(themes, null)) refresh(); };
  root.querySelectorAll("[data-edit]").forEach((b) => {
    b.onclick = async () => { if (await editStory(themes, stories.find((s) => s.id === Number(b.dataset.edit)))) refresh(); };
  });
  root.querySelectorAll("[data-delete]").forEach((b) => {
    b.onclick = async () => {
      const story = stories.find((s) => s.id === Number(b.dataset.delete));
      const ok = await modal({
        title: "Delete this story?",
        body: `<p><strong>${esc(story.title)}</strong> is removed from this browser for good.</p>`,
        actions: [{ label: "Cancel", value: false, kind: "ghost" }, { label: "Delete", value: true, kind: "danger" }],
      });
      if (!ok) return;
      await api("DELETE", `/api/stories/${story.id}`);
      refresh();
    };
  });
  const input = root.querySelector("[data-file]");
  root.querySelector("[data-import]").onclick = () => input.click();
  input.onchange = async () => {
    try {
      const found = storiesFromMarkdown(await input.files[0].text(), themes);
      const have = new Set(stories.map((s) => s.title.toLowerCase()));
      const fresh = found.filter((s) => !have.has(s.title.toLowerCase()));
      for (const story of fresh) await api("POST", "/api/stories", story);
      if (!found.length) toast("No stories found: each one needs a heading of its own.", "bad");
      else toast(fresh.length ? `Added ${fresh.length} ${fresh.length === 1 ? "story" : "stories"}` : "You already have every story in that file.", fresh.length ? "good" : "");
      refresh();
    } catch (err) { toast(err.message, "bad"); }
  };
}

// Resolves to whether something was saved.
async function editStory(themes, story, preset = []) {
  const picked = story?.themes ?? preset;
  const values = await modal({
    title: story ? "Edit story" : "Add a story",
    body: `<div class="ai-form story-form">
        <label class="field"><span>Title</span><input data-title maxlength="200" value="${esc(story?.title ?? "")}" placeholder="How you'd remember it"></label>
        <fieldset class="lang-picker"><legend>Themes</legend>
          ${themes.map((t) => `<label><input type="checkbox" value="${esc(t)}" ${picked.includes(t) ? "checked" : ""}> ${esc(t)}</label>`).join("")}</fieldset>
        ${PARTS.map(([key, label]) => `<label class="field"><span>${label}</span><textarea data-part="${key}" rows="${key === "action" ? 4 : 2}">${esc(story?.[key] ?? "")}</textarea></label>`).join("")}
      </div>`,
    actions: [{ label: "Cancel", value: null, kind: "ghost" }, { label: "Save", value: "save", kind: "primary" }],
    read: (dialog, value) => value && {
      title: dialog.querySelector("[data-title]").value,
      themes: [...dialog.querySelectorAll('input[type="checkbox"]:checked')].map((c) => c.value),
      ...Object.fromEntries(PARTS.map(([key]) => [key, dialog.querySelector(`[data-part="${key}"]`).value])),
    },
  });
  if (!values) return false;
  try {
    await (story ? api("PUT", `/api/stories/${story.id}`, values) : api("POST", "/api/stories", values));
    return true;
  } catch (err) {
    toast(err.message, "bad");
    return false;
  }
}

// ---------------------------------------------------------------- one question
// What to say about a question, once you may see it: on its page and in the review.
const materialHtml = (q) => `<h2>What they listen for</h2><p>${esc(q.looks_for)}</p>
  <h2>A good answer</h2><ul>${items(q.key_points)}</ul>
  <h2>Outline</h2><ul>${PARTS.map(([key, label]) => `<li><strong>${label}:</strong> ${esc(q.outline[key])}</li>`).join("")}</ul>
  <h2>What goes wrong</h2><ul>${items(q.pitfalls)}</ul>
  <h2>Follow-ups to expect</h2><ul>${items(q.follow_ups)}</ul>
  <h2>For senior roles</h2><p>${esc(q.senior)}</p>
  <h2>Example answer</h2>${q.example_html}`;

export async function renderBehavioralQuestion(questionId) {
  const [{ minutes, themes }, { session: active }, { sessions }, { items: stories }] = await Promise.all([
    api("GET", "/api/behavioral/questions"), api("GET", "/api/behavioral/active"), api("GET", "/api/behavioral/history"),
    api("GET", "/api/stories"),
  ]);
  const data = await api("GET", `/api/behavioral/questions/${encodeURIComponent(questionId)}`);
  const { question } = data;
  const mine = sessions.filter((s) => s.question_ids.includes(question.id));
  const fits = stories.filter((s) => s.themes.includes(question.theme));
  $app.innerHTML = `${topnav("behavioral")}<main class="page">
    <p class="faint crumbs"><a href="#/behavioral">← Behavioral</a></p>
    <h1>${esc(question.title)}</h1>
    <p class="lead">${esc(question.prompt)}</p>
    <div class="overview-actions">
      <button class="primary" data-start ${active ? "disabled" : ""}>Start a timed answer</button>
      <button data-add-story>Add a story for ${esc(question.theme.toLowerCase())}</button>
    </div>
    ${fits.length ? `<p class="dim">Your stories on this theme: ${fits.map((s) => `<strong>${esc(s.title)}</strong>`).join(", ")}.</p>` : ""}
    <div class="md algo-study">${materialHtml(data)}</div>
    <h2 class="section-title">Your attempts</h2>
    ${mine.length ? historyTable(mine) : '<p class="dim">None yet.</p>'}
  </main>`;
  $app.querySelector("[data-start]").onclick = () => startSession({ question_id: question.id }, minutes);
  $app.querySelector("[data-add-story]").onclick = async () => {
    if (await editStory(themes, null, [question.theme])) toast("Saved to your story bank", "good");
  };
  bindRows();
}

// ---------------------------------------------------------------- session
export async function renderBehavioralSession(sessionId) {
  const base = `/api/behavioral/sessions/${sessionId}`;
  let session;
  try {
    session = await api("GET", base);
  } catch (err) {
    if (err.status === 410) { go(`#/behavioral/review/${sessionId}`, { replace: true }); return undefined; }
    throw err;
  }
  const { items: stories } = await api("GET", "/api/stories");
  const count = session.questions.length;
  const st = {
    index: session.index,
    answers: Object.fromEntries(session.questions.map((q) => [q.id, session.answers[q.id] ?? null])),
    timer: { ...session.timer, syncedAt: performance.now() },
    dirty: false,
    timeUpShown: storage(`engjobkit-behavioral-timeup-${sessionId}`) === "1",
  };
  const current = () => session.questions[st.index];

  $app.innerHTML = `<div class="session behavioral-session">
    <div class="session-bar">
      <a href="#/behavioral" class="ghost" title="Back to questions" style="color:var(--text-dim)">←</a>
      <span class="title">${esc(sessionTitle(session.questions))}</span>
      <span class="mode-badge">${session.mode}</span>
      <span class="spacer"></span>
      ${recordButtonHtml()}
      <span class="timer" data-timer>--:--</span>
      <button data-pause class="${session.mode === "pausable" ? "" : "hidden"}">Pause</button>
      <button data-end class="danger">End session</button>
    </div>
    <div class="workspace" data-workspace>
      <section class="statement-pane side-pane" data-blur>
        <h2 class="ask-title behavioral-title">AI interviewer</h2>
        ${interviewPaneHtml({ placeholder: "Answer the follow-up here, or say it while recording (Ctrl+Enter)" })}
      </section>
      <div class="gutter" data-gutter-x></div>
      <section class="answer-pane" data-blur>
        <div class="prompt-card" data-question></div>
        <textarea data-answer aria-label="Your answer" placeholder="Type your answer, or press ● Record and say it out loud. Notes are fine if you're recording."></textarea>
        <div class="answer-bar">
          <span class="faint" data-words></span>
          <span class="spacer"></span>
          <button data-previous class="${count > 1 ? "" : "hidden"}">← Previous</button>
          <button data-next class="primary">Next question →</button>
        </div>
        <details class="story-peek ${stories.length ? "" : "hidden"}"><summary>Your stories</summary><div data-peek></div></details>
      </section>
    </div>
  </div>`;
  const q = (sel) => $app.querySelector(sel);
  const box = q("[data-answer]");

  // ----- the question on screen
  function renderQuestion() {
    const { title, prompt, theme, id } = current();
    q("[data-question]").innerHTML = `<div class="num">${count > 1 ? `QUESTION ${st.index + 1} OF ${count}` : esc(theme).toUpperCase()}</div>
      <h2>${esc(title)}</h2><p>${esc(prompt)}</p>`;
    box.value = st.answers[id]?.text ?? "";
    q("[data-previous]").disabled = st.index === 0;
    q("[data-next]").textContent = st.index === count - 1 ? "End & review" : "Next question →";
    // Stories on the question's theme first.
    q("[data-peek]").innerHTML = [...stories].sort((a, b) => b.themes.includes(theme) - a.themes.includes(theme))
      .map((s) => `<p><strong>${esc(s.title)}</strong> ${themeChips(s.themes)}</p>`).join("");
    renderWords();
  }
  function renderWords() {
    const words = box.value.trim().split(/\s+/).filter(Boolean).length;
    q("[data-words]").textContent = words ? `${plural(words, "word")}, about ${fmtClock((words / 140) * 60)} out loud` : "Aim for two to three minutes";
  }
  async function move(to) {
    if (to >= count) { endSession(true); return; }
    await save(to);
    renderQuestion();
    interviewer.render();
    box.focus();
  }

  // ----- saving
  async function save(index = null) {
    if ((!st.dirty && index === null) || st.timer.paused) return;
    const { id } = current();
    st.dirty = false;
    try {
      const res = await api("PUT", `${base}/answers`, { answers: { [id]: box.value }, ...(index === null ? {} : { index }) });
      st.answers[id] = { at: currentElapsed(), ...st.answers[id], text: box.value };
      if (index !== null) {
        st.index = index;
        st.answers[current().id] ??= { text: "", at: currentElapsed() };
      }
      syncTimer(res.timer);
    } catch (err) {
      st.dirty = true;
      toast(`Autosave failed: ${err.message}`, "bad");
    }
  }
  box.addEventListener("input", () => { st.dirty = true; renderWords(); });
  const autosave = setInterval(save, 3000);
  const beforeUnload = () => { save(); };
  window.addEventListener("beforeunload", beforeUnload);

  // ----- the interviewer, and recording
  const followUps = {}; // question id -> its prepared follow-ups, for when there's no API key
  async function loadFollowUps() {
    const { id } = current();
    followUps[id] ??= (await api("GET", `${base}/interviewer`)).follow_ups;
  }
  const interviewer = createInterviewer({
    track: "behavioral",
    sessionId,
    base,
    asked: session.asked,
    context: () => ({ question: current(), answer: box.value }),
    clock: () => ({ elapsed: currentElapsed(), limit: st.timer.limit, paused: Boolean(st.timer.paused) }),
    pause: async () => {
      if (session.mode === "pausable" && !st.timer.paused && currentElapsed() < st.timer.limit) await togglePause();
    },
    about: (h) => h.question_id === current().id,
    since: () => st.answers[current().id]?.at ?? 0,
    followUp: (asked) => (followUps[current().id] ?? []).find((f) => !asked.some((h) => h.answer === f)) ?? null,
    onAsked: (hint, { unasked }) => { if (unasked) toast("The interviewer has a follow-up."); },
  });

  // ----- timer and pausing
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
    el.className = `timer ${st.timer.paused ? "paused" : remaining <= 0 ? "overtime" : remaining <= 60 ? "critical" : remaining <= 120 ? "low" : ""}`;
    el.textContent = st.timer.paused ? `⏸ ${fmtClock(remaining)}` : remaining <= 0 ? `+${fmtClock(-remaining)} over` : fmtClock(remaining);
    el.title = `Elapsed ${fmtClock(elapsed)} of ${fmtClock(st.timer.limit)}`;
    const pauseBtn = q("[data-pause]");
    pauseBtn.textContent = st.timer.paused ? "Resume" : "Pause";
    pauseBtn.disabled = !st.timer.paused && remaining <= 0;
    interviewer.tick();
    if (remaining <= 0 && !st.timer.paused && !st.timeUpShown) {
      st.timeUpShown = true;
      storage(`engjobkit-behavioral-timeup-${sessionId}`, "1");
      showTimeUp();
    }
  }
  const tick = setInterval(renderTimer, 250);
  async function showTimeUp() {
    const choice = await modal({
      title: "⏰ Time's up",
      body: "<p>Finish your sentence, as you would in the room, or keep going into overtime.</p>",
      actions: [{ label: "Keep going (overtime)", value: "keep", kind: "ghost" }, { label: "End & review", value: "end", kind: "primary" }],
    });
    if (choice === "end") await endSession(false);
  }
  function applyPaused() {
    const paused = Boolean(st.timer.paused);
    $app.querySelectorAll("[data-blur]").forEach((el) => el.classList.toggle("blurred", paused));
    box.disabled = paused;
    q("[data-next]").disabled = paused;
    q("[data-previous]").disabled = paused || st.index === 0;
    q("[data-overlay]")?.remove();
    if (paused) {
      const overlay = document.createElement("div");
      overlay.className = "overlay";
      overlay.dataset.overlay = "";
      overlay.innerHTML = `<div class="card"><h2>Paused</h2>
        <p>Your work is hidden while paused. This pause is recorded.</p>
        <button class="primary" data-resume>Resume</button></div>`;
      overlay.querySelector("[data-resume]").onclick = togglePause;
      q("[data-workspace]").appendChild(overlay);
    }
    interviewer.paused(paused);
  }
  async function togglePause() {
    try {
      if (!st.timer.paused) await save();
      syncTimer(await api("POST", `${base}/${st.timer.paused ? "resume" : "pause"}`));
      applyPaused();
    } catch (err) { toast(err.message, "bad"); }
  }

  async function endSession(ask) {
    if (ask && !(await confirmEnd())) return;
    try {
      await interviewer.stopRecording();
      await api("POST", `${base}/end`, st.timer.paused ? undefined : { answers: { [current().id]: box.value } });
      st.dirty = false;
      go(`#/behavioral/review/${sessionId}`);
    } catch (err) { toast(err.message, "bad"); }
  }
  const step = async (by) => { await move(st.index + by); await loadFollowUps(); interviewer.render(); };
  q("[data-previous]").onclick = () => step(-1);
  q("[data-next]").onclick = () => step(1);
  q("[data-pause]").onclick = togglePause;
  q("[data-end]").onclick = () => endSession(true);
  resizableSplit(q("[data-workspace]"), q("[data-gutter-x]"));

  // ----- first paint
  await loadFollowUps();
  renderQuestion();
  renderTimer();
  applyPaused();
  interviewer.render();
  if (!st.timer.paused) box.focus();
  return async () => {
    await save();
    await interviewer.dispose();
    clearInterval(autosave); clearInterval(tick);
    window.removeEventListener("beforeunload", beforeUnload);
  };
}

// ---------------------------------------------------------------- review
export async function renderBehavioralReview(sessionId) {
  const base = `/api/behavioral/sessions/${sessionId}`;
  let data;
  try {
    data = await api("GET", `${base}/review`);
  } catch (err) {
    if (err.status === 409) { go(`#/behavioral/session/${sessionId}`, { replace: true }); return undefined; }
    throw err;
  }
  const r = data.results;
  const title = sessionTitle(data.questions.map((x) => x.question));
  const several = data.questions.length > 1;
  $app.innerHTML = `${topnav("")}<main class="page">
    <p class="faint crumbs"><a href="#/history">← History</a> · <a href="#/behavioral">Behavioral</a></p>
    <h1>${esc(title)}</h1>
    <p class="lead">${data.mode === "strict" ? "Strict" : "Pausable"} session · ${fmtDate(data.started_at)}</p>
    <div class="stat-grid">
      <div class="stat"><div class="label">Key points</div><div class="value" data-score></div>
        <div class="sub">tick them off below</div></div>
      <div class="stat"><div class="label">Time used</div>
        <div class="value">${fmtClock(Math.min(r.elapsed, r.time_limit))}</div>
        <div class="sub">${r.overtime_seconds > 0 ? `+ ${fmtClock(r.overtime_seconds)} overtime` : `of ${fmtClock(r.time_limit)}`}</div></div>
      <div class="stat"><div class="label">Interviewer</div>
        <div class="value">${data.asked.length}</div><div class="sub">${personaCounts(data.asked)}</div></div>
    </div>
    <div class="review-tabs">
      <div class="tabs" data-tabs></div>
      <div class="review-panel md" data-panel></div>
    </div>
  </main>`;
  const showScore = () => { $app.querySelector("[data-score]").textContent = data.score ? `${data.score.done}/${data.score.total}` : "—"; };
  showScore();

  const tabs = [
    ["answers", several ? "Your answers" : "Your answer"],
    ["feedback", "AI feedback"],
    ["asked", conversationTab(data.asked)],
    ["recording", "Recording"],
    ["material", "What they listen for"],
  ];
  const panel = $app.querySelector("[data-panel]");
  let current = null;
  let leave = () => {}; // what the tab being shown needs undone

  const answerHtml = (x) => {
    const ticked = new Set(data.assessment[x.question.id] ?? []);
    return `<section class="answer-review">
      <h2>${esc(x.question.title)}</h2>
      <p class="dim">${esc(x.question.prompt)}</p>
      <div class="assess-grid">
        <div><h3>What you said</h3>${x.answer?.text.trim() ? `<div class="answer-text">${esc(x.answer.text)}</div>`
          : `<p class="dim">${x.answer ? "Nothing typed. If you recorded it, listen back under Recording." : "You didn't get to this one."}</p>`}</div>
        <div><h3>Did you…</h3><ul class="checks">${x.key_points.map((p, i) =>
          `<li><label><input type="checkbox" data-q="${esc(x.question.id)}" data-i="${i}" ${ticked.has(i) ? "checked" : ""}> <span>${esc(p)}</span></label></li>`).join("")}</ul></div>
      </div>
    </section>`;
  };

  function show(key) {
    current = key;
    leave();
    leave = () => {};
    $app.querySelector("[data-tabs]").innerHTML = tabs.map(([k, label]) => `<button class="tab ${k === key ? "active" : ""}" data-k="${k}">${label}</button>`).join("");
    $app.querySelectorAll("[data-k]").forEach((b) => { b.onclick = () => show(b.dataset.k); });
    const open = () => current === key && panel.isConnected;
    if (key === "answers") {
      panel.innerHTML = data.questions.map(answerHtml).join("");
      panel.querySelectorAll("[data-q]").forEach((c) => {
        c.onchange = async () => {
          const id = c.dataset.q;
          const picked = [...panel.querySelectorAll(`[data-q="${id}"]:checked`)].map((x) => Number(x.dataset.i));
          try {
            Object.assign(data, await api("PUT", `${base}/assessment`, { [id]: picked }));
            showScore();
          } catch (err) { toast(err.message, "bad"); }
        };
      });
    } else if (key === "asked") {
      panel.innerHTML = conversationHtml(data.asked);
    } else if (key === "recording") {
      leave = showRecordings(panel, { track: "behavioral", sessionId, title, startedAt: data.started_at, open });
    } else if (key === "feedback") {
      leave = showFeedback(panel, {
        track: "behavioral", sessionId, base, feedback: data.feedback, open,
        onSaved: (feedback) => { data.feedback = feedback; },
        context: () => ({
          items: data.questions.filter((x) => x.answer).map((x) => ({ question: x.question, answer: x.answer.text, notes: x })),
          hints: data.asked, elapsed: r.elapsed, limit: r.time_limit,
        }),
      });
    } else {
      panel.innerHTML = data.questions.map((x) => `<section class="answer-review algo-study">${several ? `<p class="section-title">${esc(x.question.title)}</p>` : ""}${materialHtml(x)}</section>`).join("");
    }
  }
  show("answers");
  return async () => { current = null; leave(); };
}

// ---------------------------------------------------------------- history (a section of the History page)
function historyTable(sessions) {
  const rows = sessions.map((s) => {
    const active = s.status === "active";
    const href = active ? `#/behavioral/session/${s.id}` : `#/behavioral/review/${s.id}`;
    const over = s.elapsed > s.time_limit ? ` <span class="warn">+${fmtClock(s.elapsed - s.time_limit)}</span>` : "";
    return `<tr ${rowLink(href)}>
      <td><a href="${href}">${fmtDate(s.started_at)}</a></td>
      <td>${s.question_titles.map(esc).join("<br>")}</td>
      <td>${s.mode}</td>
      <td>${active ? '<span class="chip">in progress</span>' : s.score ? `${s.score.done}/${s.score.total}` : '<span class="faint">not reviewed</span>'}</td>
      <td>${s.asked || "—"}</td>
      <td>${fmtClock(Math.min(s.elapsed, s.time_limit))}${over}</td>
    </tr>`;
  }).join("");
  return `<table class="table"><tr><th>Date</th><th>Questions</th><th>Mode</th><th>Key points</th><th>Interviewer</th><th>Time</th></tr>${rows}</table>`;
}

export async function behavioralHistoryTable() {
  const { sessions } = await api("GET", "/api/behavioral/history");
  return sessions.length ? historyTable(sessions)
    : '<p class="dim">No behavioral attempts yet. <a href="#/behavioral">Start one</a>.</p>';
}
