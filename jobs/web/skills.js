// The AI skills page: one "Before you start" list with the kit to download, then a card per skill
// with the details to fill in and the prompt to copy into your AI agent. The page never runs a
// skill: the agent does, on your computer, with your own browser.

import { SKILLS, skill } from "./prompts.js";
import { py } from "./python.js";
import { allMessages, getKV } from "./store.js";
import { bindCopy, copyBlock, esc, fmtFull, mount, topnav } from "./ui.js";

const SOURCE = "https://github.com/JarLowrey/engJobKit/tree/master/jobs/job-search";
const values = Object.fromEntries(SKILLS.map((s) => [s.id, {}])); // what you typed, kept while the page is open
const link = (href, text) => `<a href="${href}" target="_blank" rel="noopener">${text}</a>`;

const INSTALL_WIN = `Expand-Archive "$HOME\\Downloads\\job-search.zip" "$HOME"
cd "$HOME\\job-search"`;
const INSTALL_UNIX = `unzip ~/Downloads/job-search.zip -d ~
cd ~/job-search`;

function beforeSection() {
  return `<section class="panel">
    <h2>Before you start</h2>
    <ol class="setup-steps">
      <li><strong>Download the kit</strong>, with all the skills.
        <div class="actions kit-download"><a class="button-like primary" href="job-search.zip" download>Download job-search.zip</a></div></li>
      <li><strong>Unzip it and start your AI agent there.</strong> Any agent that runs skills (SKILL.md) works.
        <div class="two-col">
          <div><div class="sub-label">Windows (PowerShell)</div>${copyBlock(INSTALL_WIN)}</div>
          <div><div class="sub-label">macOS or Linux</div>${copyBlock(INSTALL_UNIX)}</div>
        </div></li>
      <li><strong>Put your resume and docs in a reference folder</strong>, such as the kit's <code>reference/</code>.
        The skills use only facts from there:
        <ul class="doc-list">
          <li><strong>Career record</strong>: projects, timeline and awards. <em>Record your career</em> below writes it.</li>
          <li><strong>Brag doc</strong>: your wins, with numbers.</li>
          <li><strong>Behavioral stories</strong>: situation, action, result.</li>
          <li><strong>Project write-ups</strong>: the problem, your part, the outcome.</li>
        </ul>
        Markdown, PDF, .txt or .docx; see <code>examples/reference/</code>.</li>
      <li><strong>For skills that use Chrome</strong>, connect your agent to Chrome and sign in to LinkedIn and the
        job sites there.</li>
    </ol>
  </section>`;
}

// ---------------------------------------------------------------- skill cards

function field(s, f, apps) {
  const v = values[s.id][f.id] ?? "";
  const id = `${s.id}-${f.id}`;
  if (f.kind === "app") {
    const opts = apps.map((a) => `<option value="${esc(a.key)}" ${values[s.id].app === a.key ? "selected" : ""}>${esc(a.company)} · ${esc(a.position || "position not stated")} · ${esc(a.status)}</option>`);
    return `<label class="field" for="${id}"><span>${esc(f.label)}</span>
      <select id="${id}" data-field="${f.id}" ${apps.length ? "" : "disabled"}>
        <option value="">${apps.length ? "None" : "No applications yet"}</option>${opts.join("")}
      </select></label>`;
  }
  if (f.kind === "select") {
    const cur = v || f.options[0][0];
    return `<label class="field" for="${id}"><span>${esc(f.label)}</span><select id="${id}" data-field="${f.id}">
      ${f.options.map(([o, l]) => `<option value="${esc(o)}" ${o === cur ? "selected" : ""}>${esc(l)}</option>`).join("")}</select></label>`;
  }
  const input = f.kind === "textarea"
    ? `<textarea id="${id}" data-field="${f.id}" rows="4" placeholder="${esc(f.placeholder)}">${esc(v)}</textarea>`
    : `<input id="${id}" data-field="${f.id}" type="text" value="${esc(v)}" placeholder="${esc(f.placeholder)}">`;
  return `<label class="field" for="${id}"><span>${esc(f.label)}</span>${input}</label>`;
}

function promptArea(s) {
  const v = values[s.id];
  const text = s.prompt(v);
  const batch = s.batch?.(v) || "";
  const missingText = { "job-contacts": "Add the company.", "interview-prep": "Pick an application or add the company." }[s.id];
  return `<div class="sub-label">Prompt</div>
    ${text ? copyBlock(text, "prompt") : `<div class="empty-prompt">${esc(missingText)}</div>`}
    ${v.contextNote ? `<p class="dim small">${esc(v.contextNote)}</p>` : ""}
    ${s.after ? `<p class="dim small">${s.after}</p>` : ""}
    ${batch ? `<div class="sub-label">Or run them as a batch, from the job-search folder</div>
      ${copyBlock(batch)}
      <p class="dim small">Each step runs as its own agent. First run <code>/job-apply</code> once, so it knows where your profile is, and set <code>JOB_SEARCH_AGENT</code> (see the kit's README). Re-running skips finished steps.</p>` : ""}`;
}

function card(s, apps) {
  return `<article class="skill-card" id="skill-${s.id}" data-skill="${s.id}">
    <header><h2>${esc(s.title)}</h2>${s.browser ? '<span class="chip">Uses Chrome</span>' : ""}<code class="skill-name">/${s.id}</code></header>
    <p>${esc(s.does)}</p>
    ${s.download ? `<p>That computer needs only this file, not the kit: <a href="${s.download}" download>${s.download}</a>.
      Save it as <code>${s.id}/SKILL.md</code> in your agent's skills folder, or attach it and ask the agent to follow it.</p>` : ""}
    ${s.fields.length ? `<div class="fields">${s.fields.map((f) => field(s, f, apps)).join("")}</div>` : ""}
    <div class="prompt-area">${promptArea(s)}</div>
  </article>`;
}

// Picking an application fills the company and role, and adds what the emails say (prep_context).
async function pickApp(key, apps) {
  const v = values["interview-prep"];
  v.app = key;
  const a = apps.find((x) => x.key === key);
  if (!a) {
    Object.assign(v, { context: "", status: "", lastDate: "", contextNote: "" });
    return;
  }
  Object.assign(v, { company: a.company, role: a.position || "", status: a.status, lastDate: fmtFull(a.last_date),
    contextNote: "Reading your emails for this company…" });
  const same = apps.filter((x) => x.company === a.company);
  try {
    v.context = await py("prep_context", { applications: same, messages: await allMessages() });
    v.contextNote = "Adds your latest emails from this company, without addresses. Check it before you paste it.";
  } catch (err) {
    v.context = "";
    v.contextNote = `Couldn't read the emails: ${err.message}`;
  }
}

// focus: a skill id to scroll to. params (from the tracker's and Job finder's links): company, role,
// links (job-apply), and app (an application's key, which interview-prep reads the emails for).
export async function renderSkills(focus, params = new URLSearchParams()) {
  const apps = (await getKV("apps", [])) ?? [];
  const target = skill(focus);
  if (target) {
    for (const f of ["company", "role", "links"]) {
      if (params.has(f) && target.fields.some((x) => x.id === f)) values[target.id][f] = params.get(f);
    }
    const appKey = params.get("app");
    if (target.id === "interview-prep" && appKey && apps.some((a) => a.key === appKey)) await pickApp(appKey, apps);
  }
  const root = mount(`${topnav("skills")}<main class="page jobs">
    <h1>AI skills</h1>
    <p class="lead">Skills your AI agent runs on your computer. Copy a prompt into it; nothing is submitted or sent for you.</p>
    ${beforeSection()}
    <div class="skill-list">${SKILLS.map((s) => card(s, apps)).join("")}</div>
    <section class="panel">
      <h2>What the skills never do</h2>
      <ul class="rules">
        <li>Click Submit, or accept terms, privacy policies or attestations.</li>
        <li>Send LinkedIn requests or messages.</li>
        <li>Guess. A question your profile doesn't answer is left blank and listed for you.</li>
        <li>Type answers to questions with anti-AI instructions. They draft those, and you enter them.</li>
        <li>Use facts that aren't in your own docs, or employer-confidential detail.</li>
      </ul>
      <p class="dim small">Your files stay on your computer. Source: ${link(SOURCE, "jobs/job-search")}.</p>
    </section>
  </main>`);
  bindCopy(root);

  // Skill cards
  const refresh = (s) => { root.querySelector(`[data-skill="${s.id}"] .prompt-area`).innerHTML = promptArea(s); };
  root.querySelector(".skill-list").addEventListener("input", (e) => {
    const el = e.target.closest("[data-field]");
    const s = skill(el?.closest("[data-skill]")?.dataset.skill);
    if (!s || el.dataset.field === "app") return; // the application picker is handled on change
    values[s.id][el.dataset.field] = el.value;
    refresh(s);
  });
  root.addEventListener("change", async (e) => {
    const el = e.target.closest('select[data-field="app"]');
    if (!el) return;
    const s = skill("interview-prep");
    const pending = pickApp(el.value, apps);
    refresh(s);
    await pending;
    for (const f of ["company", "role"]) {
      const input = root.querySelector(`#interview-prep-${f}`);
      if (input) input.value = values[s.id][f] ?? "";
    }
    refresh(s);
  });
  if (target) {
    const el = root.querySelector(`#skill-${target.id}`);
    el.classList.add("focus");
    el.scrollIntoView({ block: "start" });
  } else {
    scrollTo(0, 0);
  }
}
