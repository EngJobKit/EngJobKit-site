// What every kind of session shares with the AI interviewer (interviewer.js has its prompts):
// the pane you talk to it in, recording yourself with a live transcript, and in the review the
// conversation, the recordings, and the interviewer's written review.

import { $app, api, esc, fmtClock, fmtDate, modal, storage, toast } from "./common.js";
import {
  INTERRUPT, PERSONAS, PROVIDERS, aiSettings, askApi, modelName, pastePrompt, pasteReviewPrompt,
  readReview, reviewPrompt, reviewSystem, saveAiSettings, systemPrompt, userPrompt, verdict,
} from "./interviewer.js";
import {
  clipBlob, clipExtension, createRecorder, deleteClip, listClips, recordingSupported,
} from "./recorder.js";
import { DEFAULT_SPEECH, MODELS, createTranscriber, modelSaved, transcriptionSupported } from "./transcribe.js";

// The id a session's recordings are kept under. Design sessions had recordings first, by number.
export const clipsId = (track, sessionId) => (track === "design" ? sessionId : `${track}-${sessionId}`);

const lastDialog = () => [...document.querySelectorAll(".modal-backdrop")].pop();

// ---------------------------------------------------------------- AI settings
export const aiStatus = () => {
  const s = aiSettings();
  return s.key
    ? `Using your ${PROVIDERS[s.provider].name} key (${modelName(s.provider, s.model)})`
    : "No API key: Ask copies a prompt for your own AI agent";
};

// Pick Claude, Gemini or ChatGPT, then that service's key and model. Each service keeps its own
// key, so switching back and forth loses nothing. Resolves to true when the settings changed.
export async function openAiSettings() {
  const first = aiSettings();
  const drafts = {}; // provider -> {key, model, remember} as edited in this dialog
  const pending = modal({
    title: "AI interviewer",
    body: `<p>The interviewer is the AI service you pick, with your own API key. Keys stay in this
        browser and go only to that service.</p>
      <div class="ai-form">
        <fieldset class="lang-picker"><legend>Service</legend>
          ${Object.entries(PROVIDERS).map(([id, p]) => `<label><input type="radio" name="ai-provider" value="${id}" ${id === first.provider ? "checked" : ""}> ${p.name}</label>`).join("")}
        </fieldset>
        <label class="field"><span data-key-label></span>
          <input type="password" data-key autocomplete="off" spellcheck="false" placeholder="Paste your key"></label>
        <label class="field"><span>Model</span>
          <input data-model list="ai-models" autocomplete="off" spellcheck="false"><datalist id="ai-models"></datalist></label>
        <label class="check"><input type="checkbox" data-remember> Remember the key in this browser</label>
        <p class="faint" style="margin:0"><a data-key-link target="_blank" rel="noopener"></a> · Pick a model or type any model ID.</p>
      </div>
      <p class="faint">No key? Ask copies a prompt to paste into any AI agent, and you paste the reply back.</p>`,
    actions: [
      { label: "Remove key", value: "remove", kind: "ghost danger" },
      { label: "Cancel", value: null, kind: "ghost" },
      { label: "Save", value: "save", kind: "primary" },
    ],
    read: (dialog, value) => {
      if (!value) return null;
      const provider = dialog.querySelector('[name="ai-provider"]:checked').value;
      keep(provider);
      return { value, provider };
    },
  });
  const dialog = lastDialog();
  const $ = (s) => dialog.querySelector(s);
  function keep(provider) {
    drafts[provider] = { provider, key: $("[data-key]").value, model: $("[data-model]").value, remember: $("[data-remember]").checked };
  }
  function show(provider) {
    const s = drafts[provider] ?? aiSettings(provider);
    const p = PROVIDERS[provider];
    $("[data-key-label]").textContent = `${p.api} key`;
    $("[data-key]").value = s.key;
    $("[data-model]").value = s.model;
    $("#ai-models").innerHTML = p.models.map(([id, name]) => `<option value="${id}">${esc(name)}</option>`).join("");
    $("[data-remember]").checked = s.remember || !s.key;
    $("[data-key-link]").href = p.keyUrl;
    $("[data-key-link]").textContent = `Get a ${p.api} key`;
    const saved = aiSettings(provider).key;
    [...dialog.querySelectorAll(".actions button")].find((b) => b.textContent === "Remove key").style.display = saved ? "" : "none";
  }
  let current = first.provider;
  dialog.querySelectorAll('[name="ai-provider"]').forEach((radio) => {
    radio.onchange = () => { keep(current); current = radio.value; show(current); };
  });
  show(current);

  const result = await pending;
  if (!result) return false;
  if (result.value === "remove") {
    saveAiSettings({ ...aiSettings(result.provider), key: "", remember: false });
    return true;
  }
  // Save every service edited here, the picked one last so it becomes the one in use.
  const order = Object.keys(drafts).filter((p) => p !== result.provider).concat(result.provider);
  for (const p of order) saveAiSettings(drafts[p]);
  return true;
}

// The "AI interviewer" row on a track's home page: what it does, and its settings.
export function aiRow(text) {
  return `<h2 class="section-title">AI interviewer</h2>
    <div class="random-row">
      <span class="dim">${text}</span>
      <span class="faint" data-ai-status>${esc(aiStatus())}</span>
      <button class="small" data-ai-settings>AI settings</button>
    </div>`;
}
export function bindAiRow() {
  $app.querySelector("[data-ai-settings]").onclick = async () => {
    if (await openAiSettings()) $app.querySelector("[data-ai-status]").textContent = aiStatus();
  };
}

// ---------------------------------------------------------------- prompts for your own AI agent
// Puts the prompt on the clipboard. A long transcription can outlast the click's permission to
// write there; then a dialog shows it, and its Copy button is a fresh click. Resolves to whether
// it's on the clipboard already.
async function copyPrompt(text) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch { /* the dialog */ }
  const shown = modal({
    title: "Copy this prompt",
    body: `<p>Paste it into your AI agent, then paste the reply back.</p>
      <textarea class="prompt-copy" readonly rows="12">${esc(text)}</textarea>
      <p style="margin-bottom:0"><button class="small" data-copy-prompt>Copy</button></p>`,
    actions: [{ label: "Done", value: true, kind: "primary" }],
  });
  const dialog = lastDialog();
  dialog.querySelector("[data-copy-prompt]").onclick = async (e) => {
    try {
      await navigator.clipboard.writeText(text);
      e.target.textContent = "Copied";
    } catch {
      const box = dialog.querySelector(".prompt-copy");
      box.focus();
      box.select();
    }
  };
  await shown;
  return false;
}

// A session's recordings as text for a prompt, transcribed in this browser. `status` shows the
// progress; `working` gets {skip()} while it waits, then null. Resolves to {lines: [{at, text}]
// or null when the prompt goes without, note: for the status line}.
async function transcriptFor({ id, transcriber, status, working, closed = () => false }) {
  let clips = [];
  try { clips = await listClips(id); } catch { /* recordings unavailable: none to add */ }
  if (!clips.length) return { lines: null, note: "" };
  if (!transcriber) return { lines: null, note: " without a transcript (this browser can't make one)" };
  const pct = (part, whole) => `${whole > 0 ? Math.min(100, Math.round((100 * part) / whole)) : 0}%`;
  let waiting = true;
  let skip;
  const skipped = new Promise((resolve) => { skip = () => resolve("skip"); });
  const onProgress = (p) => {
    if (!waiting || closed()) return; // skipped: it still finishes, saved for next time
    status(p.phase === "load"
      ? `Loading the speech model (${p.mb} MB the first time)… ${pct(p.loaded, p.mb * 1e6)}`
      : `Transcribing your recording… ${pct(p.done, p.total)}`);
  };
  status("Transcribing your recording…");
  working({ skip });
  try {
    const lines = await Promise.race([transcriber.transcript({ onProgress }), skipped]);
    if (lines === "skip") return { lines: null, note: " without the transcript" };
    return { lines, note: lines?.length ? " with your recording's transcript" : " (nothing heard in your recording yet)" };
  } catch (err) {
    if (!closed()) toast(err.message, "bad");
    return { lines: null, note: " without the transcript" };
  } finally {
    waiting = false;
    working(null);
  }
}

// A statement's HTML as text, for a prompt: one line per block, list items marked.
export function plainText(html) {
  const el = document.createElement("template");
  el.innerHTML = html.replace(/<li\b[^>]*>/g, "$&- ").replace(/<\/(p|li|pre|h\d|tr|div|ul|ol)>/g, "$&\n").replace(/<\/t[dh]>/g, "$& ");
  el.content.querySelectorAll("svg, style").forEach((x) => x.remove());
  return el.content.textContent.replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
}

// ---------------------------------------------------------------- the conversation
export function hintEntryHtml(h) {
  const mark = h.profile === "strict" ? verdict(h.answer) : null;
  const how = { pasted: "pasted", "built-in": "from the question's follow-ups" }[h.source];
  const nothing = h.profile === "probing" ? "Their question" : "Hint, no question";
  return `<li class="hint-entry ${esc(h.profile)}">
    <div class="hint-meta">${fmtClock(h.at)} · <strong>${esc(PERSONAS[h.profile]?.name ?? h.profile)}</strong>${how ? ` · <span class="faint">${how}</span>` : ""}</div>
    <div class="hint-q">${h.question ? esc(h.question) : `<span class="faint">${nothing}</span>`}</div>
    <div class="hint-a">${mark ? `<span class="verdict ${mark}">${mark === "yes" ? "✓" : "✗"}</span>` : ""}${esc(h.answer)}</div>
  </li>`;
}

export const conversationHtml = (hints) => (hints.length
  ? `<ol class="hint-log review">${hints.map(hintEntryHtml).join("")}</ol>`
  : '<p class="dim">You didn\'t talk to the interviewer in this session.</p>');

export const conversationTab = (hints) => `Interviewer${hints.length ? ` <span class="badge">${hints.length}</span>` : ""}`;

// "2 strict · 1 probing", for a review's stats.
export const personaCounts = (hints) => Object.keys(PERSONAS)
  .map((k) => [PERSONAS[k].name.toLowerCase(), hints.filter((h) => h.profile === k).length])
  .filter(([, n]) => n).map(([name, n]) => `${n} ${name}`).join(" · ") || "none";

// ---------------------------------------------------------------- the pane in a session
export function interviewPaneHtml({ placeholder = "Ask a question, or leave it blank for a hint (Ctrl+Enter)" } = {}) {
  return `<div class="ask-pane">
    <div class="persona-pick" role="radiogroup" aria-label="Interviewer">
      ${Object.entries(PERSONAS).map(([k, p]) => `<button class="persona" role="radio" data-persona="${k}">
        <strong>${p.name}</strong><span>${p.blurb}</span></button>`).join("")}
    </div>
    <ol class="hint-log" data-log aria-live="polite"></ol>
    <div class="ask-form">
      <textarea data-ask rows="2" placeholder="${esc(placeholder)}" aria-label="Your question or answer"></textarea>
      <div class="ask-actions">
        <button class="primary" data-send>Ask</button>
        <span class="ask-status" data-ask-status></span>
        <button class="ghost small hidden" data-skip title="Go on without the transcript">Skip</button>
        <button class="ghost small" data-ai-settings>AI settings</button>
      </div>
      <label class="check interrupt hidden" data-interrupt-row><input type="checkbox" data-interrupt>
        Let them interrupt me every few minutes</label>
      <div class="paste-back hidden" data-paste>
        <textarea data-reply rows="3" placeholder="Paste your AI agent's reply" aria-label="Your AI agent's reply"></textarea>
        <div class="ask-actions"><button class="primary small" data-save-reply>Add reply</button>
          <button class="ghost small" data-cancel-paste>Cancel</button></div>
      </div>
      <p class="faint ask-mode" data-ask-mode></p>
    </div>
  </div>`;
}

// For the session bar.
export const recordButtonHtml = () => `<span class="rec-status hidden" data-rec-status aria-live="polite"></span>
  <button class="rec-btn ${recordingSupported() ? "" : "hidden"}" data-rec title="Record sound only. It stays in this browser.">● Record</button>`;

// Which speech model transcribes the recording about to start: a key of MODELS, or null to not
// record after all. The last choice is preselected, and a model already in this browser says so.
async function chooseSpeech() {
  const last = MODELS[storage("engjobkit-design-speech")] ? storage("engjobkit-design-speech") : DEFAULT_SPEECH;
  const { fast, accurate } = MODELS;
  const [fastSaved, accurateSaved] = await Promise.all([modelSaved(fast), modelSaved(accurate)]);
  const about = (m, saved) => `${m.label}, ${m.params}M parameters, ${m.mb} MB ${saved ? "(already downloaded)" : "download"}`;
  const pending = modal({
    title: "Transcribe with which model?",
    body: `<p>Your recording is transcribed in this browser as you talk, for the AI interviewer. The
        model loads when you pick it, and downloads only the first time.</p>
      <ul class="mode-help">
        <li><strong>${fast.name}</strong> &mdash; ${about(fast, fastSaved)}. About twice as fast; mishears more words.</li>
        <li><strong>${accurate.name}</strong> &mdash; ${about(accurate, accurateSaved)}. Better with technical terms.</li>
      </ul>`,
    actions: [
      { label: "Cancel", value: null, kind: "ghost" },
      { label: fast.name, value: "fast", kind: last === "fast" ? "primary" : "" },
      { label: accurate.name, value: "accurate", kind: last === "accurate" ? "primary" : "" },
    ],
  });
  lastDialog()?.querySelector(".actions .primary")?.focus();
  const choice = await pending;
  if (choice) storage("engjobkit-design-speech", choice);
  return choice;
}

// Seconds between the interviewer's interruptions, when you let it.
const INTERRUPT_EVERY = { design: 480, algo: 420, coding: 900, behavioral: 120 };

/**
 * Runs the pane and the Record button of a session that shows them.
 *   track, sessionId, base   base: the session's API path, "/api/design/sessions/3"
 *   asked                    the conversation so far
 *   context()                userPrompt's ctx for the work on screen, without the conversation
 *   clock()                  {elapsed, limit, paused} now
 *   pause()                  pauses a pausable session (for the settings dialog), if it can
 *   about()                  the entries that belong to what's on screen (default: all)
 *   since()                  the transcript starts here, in seconds (default: 0)
 *   followUp(asked)          a prepared follow-up question for when there's no API key, or null
 *   onAsked(entry, {unasked})
 * Returns {render, tick, paused, recording, stopRecording, dispose}: call tick() with the timer,
 * paused(bool) when that changes, and render() when what's on screen does.
 */
export function createInterviewer({
  track, sessionId, base, asked, context, clock, pause = async () => {}, about = () => true, since = () => 0,
  followUp = () => null, onAsked = () => {},
}) {
  const q = (sel) => $app.querySelector(sel);
  const askBox = q("[data-ask]");
  const replyBox = q("[data-reply]");
  const personaKey = `engjobkit-${track}-persona`;
  const st = {
    asked,
    persona: PERSONAS[storage(personaKey)] ? storage(personaKey) : track === "behavioral" ? "probing" : "strict",
    asking: false,
    transcribing: null, // {skip()} while a prompt waits for the recording's transcript
    pending: null, // {profile, question} of a prompt copied for the visitor's own agent
    interrupt: storage("engjobkit-interrupt") === "1",
    spokeAt: clock().elapsed,
    closed: false,
  };
  const notes = new Map(); // question title -> the interviewer's notes, fetched for the first request

  // ----- recording (sound only)
  const id = clipsId(track, sessionId);
  const recorder = recordingSupported()
    ? createRecorder({ sessionId: id, elapsed: () => clock().elapsed, onChange: () => { renderRec(); transcriber?.recordingChanged(); } })
    : null;
  // Transcribes the recording while it's made, for the interviewer's prompts.
  const transcriber = recorder && transcriptionSupported() ? createTranscriber({ sessionId: id, recorder }) : null;
  function renderRec() {
    const btn = q("[data-rec]");
    if (!btn || !recorder) return;
    const state = recorder.state();
    btn.classList.toggle("on", state !== "inactive");
    btn.classList.toggle("held", state === "paused");
    btn.textContent = state === "inactive" ? "● Record" : `${state === "paused" ? "⏸" : "■"} ${fmtClock(recorder.seconds())}`;
    btn.title = state === "inactive" ? "Record sound only. It stays in this browser." : "Stop recording";
    btn.disabled = clock().paused && state === "inactive";
  }
  // Loads the speech model picked for a recording, at once (the microphone may still be asking),
  // with its progress beside the Record button. Once loaded it stays loaded for the page.
  const loadedModels = new Set(); // ids
  let lastLoad = 0;
  async function loadSpeech(model) {
    if (loadedModels.has(model.id)) return;
    const el = q("[data-rec-status]");
    const mine = ++lastLoad;
    const show = (text) => {
      if (st.closed || mine !== lastLoad) return;
      el.textContent = text;
      el.classList.toggle("hidden", !text);
    };
    const saved = await modelSaved(model);
    const loading = "Loading speech model…";
    show(saved ? loading : `Downloading speech model… 0 of ${model.mb} MB`);
    try {
      await transcriber.load(model, (loaded) => {
        const mb = Math.floor(loaded / 1e6);
        if (!saved) show(mb < model.mb ? `Downloading speech model… ${mb} of ${model.mb} MB` : loading);
      });
      loadedModels.add(model.id);
      show("Speech model ready");
      setTimeout(() => show(""), 4000);
    } catch (err) {
      show("");
      if (!st.closed) toast(err.message, "bad");
    }
  }
  q("[data-rec]").onclick = async () => {
    if (!recorder) return;
    try {
      if (recorder.state() === "inactive") {
        if (clock().paused) return;
        const speech = transcriber ? await chooseSpeech() : null;
        if (transcriber && !speech) return;
        if (clock().paused || recorder.state() !== "inactive") return; // paused while choosing
        if (speech) loadSpeech(MODELS[speech]);
        await recorder.start(speech ? { speech } : {});
        toast("Recording sound. Stop it any time; it plays back in the review.", "good");
      } else {
        await recorder.stop();
        toast("Recording saved in this browser.");
      }
    } catch (err) { toast(err.message, "bad"); }
    renderRec();
  };

  // ----- the pane
  const status = (text, bad = false) => {
    if (st.closed) return;
    const el = q("[data-ask-status]");
    el.textContent = text;
    el.classList.toggle("fail", bad);
  };
  const canned = () => (st.persona === "probing" && !askBox.value.trim() ? followUp(st.asked.filter(about)) : null);
  function renderAsk() {
    if (st.closed) return;
    const { key } = aiSettings();
    const { paused } = clock();
    $app.querySelectorAll("[data-persona]").forEach((b) => {
      b.classList.toggle("on", b.dataset.persona === st.persona);
      b.setAttribute("aria-checked", String(b.dataset.persona === st.persona));
    });
    const send = q("[data-send]");
    send.textContent = st.asking ? "Asking…" : st.transcribing ? "Transcribing…" : key ? "Ask"
      : canned() ? "Ask me a follow-up" : "Copy prompt";
    send.disabled = Boolean(st.asking || st.transcribing || paused);
    askBox.disabled = paused;
    q("[data-skip]").classList.toggle("hidden", !st.transcribing);
    q("[data-interrupt-row]").classList.toggle("hidden", !(key && st.persona === "probing"));
    q("[data-interrupt]").checked = st.interrupt;
    q("[data-ask-mode]").textContent = key
      ? `${aiStatus()}. Requests include your ${track === "design" ? "board" : track === "behavioral" ? "answer" : "code"} and a transcript of any recording.`
      : canned() ? "No API key: these are the question's prepared follow-ups. Answer them out loud or in the answer box, or type here to ask your own AI agent."
      : "No API key: Copy prompt puts the request, with a transcript of any recording, on your clipboard for any AI agent. Paste its reply back here.";
  }
  function renderLog() {
    if (st.closed) return;
    const log = q("[data-log]");
    const shown = st.asked.filter(about);
    log.innerHTML = shown.length
      ? shown.map(hintEntryHtml).join("")
      : `<li class="hint-empty faint">${track === "behavioral"
        ? "Answer first, then let the interviewer follow up."
        : "Pick an interviewer and ask. A blank question asks for a hint on where you are, or for Probing, their next question."}</li>`;
    log.scrollTop = log.scrollHeight;
  }
  async function logHint(hint, { unasked = false } = {}) {
    const res = await api("POST", `${base}/hints`, hint);
    st.asked = res.asked;
    st.spokeAt = clock().elapsed;
    renderLog();
    renderAsk();
    onAsked(res.hint, { unasked });
  }
  const fullContext = (lines) => {
    const { elapsed, limit } = clock();
    return { track, elapsed, limit, ...context(), hints: st.asked.filter(about), transcript: lines?.filter((l) => l.at >= since()) };
  };
  const transcript = () => transcriptFor({
    id, transcriber, status, closed: () => st.closed,
    working: (job) => { st.transcribing = job; renderAsk(); },
  });

  // question: what you typed, or INTERRUPT when the interviewer speaks up by itself.
  async function ask(question) {
    if (st.asking || st.transcribing || clock().paused) return;
    const settings = aiSettings();
    const persona = st.persona;
    const unasked = question === INTERRUPT;
    if (!settings.key) {
      const prepared = canned();
      if (prepared) await logHint({ profile: persona, question: "", answer: prepared, source: "built-in" });
      else await copyForAgent(persona, question);
      return;
    }
    const said = await transcript();
    if (st.closed) return;
    st.asking = true;
    status(unasked ? "" : "Thinking…");
    renderAsk();
    try {
      const { title } = context().question;
      if (!notes.has(title)) notes.set(title, await api("GET", `${base}/interviewer`));
      const { text } = await askApi(settings, {
        system: systemPrompt(persona, notes.get(title), track), user: userPrompt(fullContext(said.lines), question),
      });
      await logHint({ profile: persona, question: unasked ? "" : question, answer: text, source: "api" }, { unasked });
      if (!unasked) askBox.value = "";
      status("");
    } catch (err) {
      status(err.message, true);
      st.spokeAt = clock().elapsed; // an interruption that failed waits its turn again
    } finally {
      st.asking = false;
      renderAsk();
    }
  }

  async function copyForAgent(persona, question) {
    const said = await transcript();
    if (st.closed) return;
    const copied = await copyPrompt(pastePrompt(persona, fullContext(said.lines), question));
    if (st.closed) return;
    st.pending = { profile: persona, question };
    q("[data-paste]").classList.remove("hidden");
    replyBox.focus();
    status(copied ? `Copied${said.note}. Paste it into your AI agent, then paste the reply below.` : "");
  }
  async function saveReply() {
    const answer = replyBox.value.trim();
    if (!answer || !st.pending) return;
    try {
      await logHint({ ...st.pending, answer, source: "pasted" });
      replyBox.value = "";
      askBox.value = "";
      closePaste();
    } catch (err) { status(err.message, true); }
  }
  function closePaste() {
    st.pending = null;
    replyBox.value = "";
    q("[data-paste]").classList.add("hidden");
    status("");
    renderAsk();
  }

  $app.querySelectorAll("[data-persona]").forEach((b) => {
    b.onclick = () => { st.persona = b.dataset.persona; storage(personaKey, st.persona); renderAsk(); };
  });
  q("[data-send]").onclick = () => ask(askBox.value.trim());
  q("[data-skip]").onclick = () => st.transcribing?.skip();
  q("[data-interrupt]").onchange = (e) => {
    st.interrupt = e.target.checked;
    st.spokeAt = clock().elapsed;
    storage("engjobkit-interrupt", st.interrupt ? "1" : "0");
  };
  askBox.addEventListener("input", renderAsk);
  askBox.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); e.stopPropagation(); ask(askBox.value.trim()); }
  });
  q("[data-save-reply]").onclick = saveReply;
  q("[data-cancel-paste]").onclick = closePaste;
  // Setting up the AI isn't interview time: a pausable session pauses first, so the Paused card
  // sits behind the dialog, and stays paused after it closes. A strict session's clock runs on.
  q("[data-ai-settings]").onclick = async () => {
    await pause();
    if (await openAiSettings()) { status(""); renderAsk(); }
  };

  renderLog();
  renderAsk();
  renderRec();
  return {
    render: () => { renderLog(); renderAsk(); },
    tick() {
      if (recorder && recorder.state() !== "inactive") renderRec();
      const { elapsed, limit, paused } = clock();
      if (st.interrupt && st.persona === "probing" && !paused && !st.asking && !st.transcribing && elapsed < limit
        && elapsed - st.spokeAt >= INTERRUPT_EVERY[track] && aiSettings().key) ask(INTERRUPT);
    },
    paused(paused) {
      if (recorder) { if (paused) recorder.pause(); else recorder.resume(); }
      renderRec();
      renderAsk();
    },
    recording: () => recorder?.state() === "recording",
    stopRecording: () => recorder?.stop(),
    dispose() {
      st.closed = true;
      transcriber?.stop();
      return recorder?.stop().catch(() => {});
    },
  };
}

// ---------------------------------------------------------------- in the review: recordings
const fileSize = (bytes) => (bytes < 1048576 ? `${Math.max(1, Math.round(bytes / 1024))} KB` : `${(bytes / 1048576).toFixed(1)} MB`);

// Draws a session's recordings into `panel`; returns a function that frees them. `open()` says
// whether the panel still shows them (loading takes a moment).
export function showRecordings(panel, { track, sessionId, title, startedAt, open }) {
  const urls = []; // object URLs of the recordings shown
  const free = () => { while (urls.length) URL.revokeObjectURL(urls.pop()); };
  const id = clipsId(track, sessionId);

  async function draw() {
    let clips;
    try { clips = await listClips(id); } catch { clips = null; }
    if (!open()) return;
    if (!clips) { panel.innerHTML = '<p class="dim">This browser can\'t open its saved recordings.</p>'; return; }
    if (!clips.length) {
      panel.innerHTML = '<p class="dim">No recording. Press ● Record during a session to capture sound only.</p>';
      return;
    }
    const blobs = await Promise.all(clips.map((c) => clipBlob(c)));
    if (!open()) return;
    const slug = title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
    panel.innerHTML = `<p class="dim" style="margin-top:0">Saved in this browser only, and not part of the history export. Download to keep a copy.</p>
      <ul class="clips">${clips.map((c, i) => {
        const url = URL.createObjectURL(blobs[i]);
        urls.push(url);
        const name = `${slug}-${fmtDate(startedAt).replace(/[^\w]+/g, "-")}-${i + 1}.${clipExtension(c.mime)}`;
        return `<li class="clip">
          <div class="clip-meta"><strong>Recording ${i + 1}</strong> · started at ${fmtClock(c.started_at)} ·
            ${fmtClock(c.duration)} long · ${fileSize(blobs[i].size)}</div>
          <audio controls preload="metadata" src="${url}"></audio>
          <div class="clip-actions"><a class="button-link" href="${url}" download="${esc(name)}">Download</a>
            <button class="small danger" data-delete-clip="${esc(c.id)}">Delete</button></div>
        </li>`;
      }).join("")}</ul>`;
    panel.querySelectorAll("[data-delete-clip]").forEach((b) => {
      b.onclick = async () => {
        const ok = await modal({
          title: "Delete this recording?",
          body: "<p>It's removed from this browser for good.</p>",
          actions: [{ label: "Cancel", value: false, kind: "ghost" }, { label: "Delete", value: true, kind: "danger" }],
        });
        if (!ok) return;
        await deleteClip(b.dataset.deleteClip);
        free();
        draw();
      };
    });
  }
  panel.innerHTML = '<p class="dim">Loading…</p>';
  draw();
  return free;
}

// ---------------------------------------------------------------- in the review: written feedback
const COVERED = { yes: ["✓", "pass", "Covered"], partly: ["◐", "warn", "Partly covered"], no: ["✗", "fail", "Missing"] };
const VERDICT_KIND = { "strong hire": "good", hire: "good", "lean hire": "good", "lean no hire": "bad", "no hire": "bad" };
const listHtml = (tag, items) => `<${tag}>${items.map((x) => `<li>${esc(x)}</li>`).join("")}</${tag}>`;

export function feedbackHtml({ review: r, model, source, at }) {
  const meter = (n) => `<span class="level-dots" role="img" aria-label="${n} of 4">${[1, 2, 3, 4].map((i) => `<i class="${i <= n ? (n >= 3 ? "on" : "over") : ""}"></i>`).join("")}</span>`;
  return `<div class="feedback">
    <p class="feedback-summary">${r.verdict ? `<span class="chip ${VERDICT_KIND[r.verdict.toLowerCase()] ?? ""}">${esc(r.verdict)}</span> ` : ""}${esc(r.summary)}</p>
    ${r.scores.length ? `<ul class="feedback-scores">${r.scores.map((x) => `<li><strong>${esc(x.name)}</strong>${meter(x.score)}<span class="dim">${esc(x.why)}</span></li>`).join("")}</ul>` : ""}
    ${r.improve.length ? `<h3>Work on next</h3>${listHtml("ol", r.improve)}` : ""}
    ${r.strengths.length ? `<h3>Keep doing</h3>${listHtml("ul", r.strengths)}` : ""}
    ${r.points.length ? `<h3>What you covered</h3><ul class="feedback-points">${r.points.map((x) => {
      const [mark, cls, label] = COVERED[x.covered];
      return `<li><span class="${cls}" role="img" aria-label="${label}">${mark}</span><div>${esc(x.point)}${x.evidence ? `<div class="faint">${esc(x.evidence)}</div>` : ""}</div></li>`;
    }).join("")}</ul>` : ""}
    ${r.follow_up ? `<h3>What they'd ask next</h3><p>${esc(r.follow_up)}</p>` : ""}
    <p class="faint">Written by ${source === "pasted" ? "your AI agent" : esc(model ? Object.keys(PROVIDERS).map((p) => modelName(p, model)).find((n) => n !== model) ?? model : "AI")},
      ${fmtDate(at)}. It can misjudge: weigh it against the reference.</p>
  </div>`;
}

/**
 * The "AI feedback" panel of a review: the saved feedback, or a button that asks for it.
 *   context()   reviewPrompt's ctx, without the transcript
 *   onSaved(feedback)
 */
export function showFeedback(panel, { track, sessionId, base, feedback, context, open, onSaved }) {
  let transcriber = null; // made when a recording needs one
  let job = null;
  const draw = (message = "", bad = false) => {
    if (!open()) return;
    const { key } = aiSettings();
    panel.innerHTML = `${feedback ? feedbackHtml(feedback) : `<p class="dim" style="margin-top:0">The interviewer reads your work, the
        conversation and a transcript of any recording, compares them with the reference, and writes what a hiring
        committee would hear: a verdict, scores with evidence, and what to work on.</p>`}
      <div class="ask-form feedback-form">
        <div class="ask-actions">
          <button class="${feedback ? "small" : "primary"}" data-write>${key ? (feedback ? "Write it again" : "Write my feedback") : "Copy prompt"}</button>
          <span class="ask-status ${bad ? "fail" : ""}" data-status>${esc(message)}</span>
          <button class="ghost small hidden" data-skip-job>Skip</button>
          <button class="ghost small" data-ai-settings>AI settings</button>
        </div>
        ${key ? "" : `<p class="faint ask-mode">No API key: copy the prompt into any AI agent, then paste its whole reply here.</p>
          <textarea data-reply rows="4" placeholder="Paste your AI agent's reply" aria-label="Your AI agent's reply"></textarea>
          <div class="ask-actions"><button class="small" data-save-reply>Add feedback</button></div>`}
      </div>`;
    panel.querySelector("[data-write]").onclick = write;
    panel.querySelector("[data-skip-job]").onclick = () => job?.skip();
    panel.querySelector("[data-ai-settings]").onclick = async () => { if (await openAiSettings()) draw(); };
    const save = panel.querySelector("[data-save-reply]");
    if (save) save.onclick = () => store(panel.querySelector("[data-reply]").value, "pasted", null);
  };
  const status = (text, bad = false) => {
    const el = open() && panel.querySelector("[data-status]");
    if (!el) return;
    el.textContent = text;
    el.classList.toggle("fail", bad);
  };

  async function store(text, source, model) {
    try {
      ({ feedback } = await api("PUT", `${base}/feedback`, { review: readReview(text), source, model }));
      onSaved(feedback);
      draw();
    } catch (err) { status(err.message, true); }
  }

  async function write() {
    const button = panel.querySelector("[data-write]");
    button.disabled = true;
    try {
      const id = clipsId(track, sessionId);
      if (transcriptionSupported()) transcriber ??= createTranscriber({ sessionId: id });
      const said = await transcriptFor({
        id, transcriber, status, closed: () => !open(),
        working: (now) => { job = now; panel.querySelector("[data-skip-job]")?.classList.toggle("hidden", !now); },
      });
      if (!open()) return;
      const ctx = { track, ...await context(), transcript: said.lines };
      const settings = aiSettings();
      if (!settings.key) {
        const copied = await copyPrompt(pasteReviewPrompt(ctx));
        status(copied ? `Copied${said.note}. Paste it into your AI agent, then paste the reply below.` : "");
        return;
      }
      status("Reading your session… this can take a minute.");
      const { text, model } = await askApi(settings, { system: reviewSystem(track), user: reviewPrompt(ctx), effort: "medium" });
      await store(text, "api", model);
    } catch (err) {
      status(err.message, true);
    } finally {
      button.disabled = false;
    }
  }
  draw();
  return () => transcriber?.stop();
}
