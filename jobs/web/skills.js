// The AI skills page: a short "Before you start" list, then a card per skill, grouped in sections,
// with the details to fill in and a button that copies the whole skill, to paste into your AI
// agent. The page never runs a skill: the agent does, on your computer, with your own browser.

import { SECTIONS, SKILLS, compose, skill } from "./prompts.js";
import { py } from "./python.js";
import { allMessages, getKV } from "./store.js";
import { copyText, esc, fmtFull, mount, topnav } from "./ui.js";

const SOURCE = "https://github.com/EngJobKit/EngJobKit-site/tree/master/jobs/job-search";
const values = Object.fromEntries(SKILLS.map((s) => [s.id, {}])); // what you typed, kept while the page is open
const link = (href, text) => `<a href="${href}" target="_blank" rel="noopener">${text}</a>`;

// Each skill's instructions, from the build. Loaded with the page, so that a click can copy at once.
let instructions = null;
async function loadInstructions() {
  if (instructions) return instructions;
  try {
    const res = await fetch("skills.json", { cache: "no-cache" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    instructions = await res.json();
  } catch (err) {
    console.error(err);
    return {}; // the cards say so, and the next visit tries again
  }
  return instructions;
}

// The folder we suggest, with the file names the skills and the examples use.
const FILE_TREE = `job-search/                  in your home folder
└─ reference/
   ├─ resume.pdf             your current resume: add it yourself
   ├─ career-record.md       projects, timeline and awards
   ├─ brag-doc.md            your wins, with numbers
   ├─ behavioral-stories.md  situation, action, result
   ├─ project-name.md        one per project: problem, your part, outcome
   └─ profile.yaml           your application profile`;

function beforeSection() {
  return `<section class="panel">
    <h2>Before you start</h2>
    <p class="callout caution"><strong>Always read an agent's instructions, and any code, before running them on your
      data or computer.</strong> Each skill's <em>See what gets copied</em> shows its full text.</p>
    <ol class="setup-steps">
      <li><strong>Set up an AI agent</strong> that can access files on your computer.</li>
      <li><strong>Gather your job artifacts into a folder.</strong> Recommended file structure:
        <pre class="file-tree">${FILE_TREE}</pre>
        <p>Docs can be Markdown, PDF, .txt or .docx; see the ${link(`${SOURCE}/examples/reference`, "examples")}.</p>
        <p><strong>Note:</strong> <a href="#/skills/career-record">Record your career</a> creates these documents for
          you.</p></li>
      <li><strong>Connect your browser if a skill needs it.</strong> Some skills require your agent to have a browser
        connection and be signed in to third-party sites. The badges on each skill show which.</li>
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
    : `<input id="${id}" data-field="${f.id}" type="text" ${f.kind === "number" ? 'inputmode="numeric"' : ""} value="${esc(v)}" placeholder="${esc(f.placeholder)}">`;
  return `<label class="field" for="${id}"><span>${esc(f.label)}</span>${input}</label>`;
}

function badges(s) {
  const chips = (s.accounts ?? []).map((a) => `<span class="chip account">${esc(a)} account</span>`);
  if (s.browser) chips.unshift('<span class="chip">Uses Chrome</span>');
  return chips.length ? `<div class="badges">${chips.join("")}</div>` : "";
}

function card(s, apps) {
  return `<article class="skill-card" id="skill-${s.id}" data-skill="${s.id}">
    <header><h3>${esc(s.title)}</h3>${badges(s)}</header>
    <p>${esc(s.does)}</p>
    ${s.fields.length ? `<div class="fields">${s.fields.map((f) => field(s, f, apps)).join("")}</div>` : ""}
    <div class="copy-area">
      <div class="actions"><button class="primary" data-copy-skill>Copy skill</button>${s.upload ? `<a class="button-like" href="${s.upload}">Upload results here</a>` : ""}<span class="dim small" data-missing></span></div>
      <p class="dim small" data-note></p>
      <details class="skill-text"><summary>See what gets copied</summary><pre></pre></details>
      ${s.after ? `<p class="dim small">${s.after}</p>` : ""}
    </div>
  </article>`;
}

const section = (name, apps) => `<section class="skill-section">
  <h2>${esc(name)}</h2>
  <div class="skill-list">${SKILLS.filter((s) => s.section === name).map((s) => card(s, apps)).join("")}</div>
</section>`;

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
    v.contextNote = "Adds your latest emails from this company, without addresses. Check them under “See what gets copied” before you paste.";
  } catch (err) {
    v.context = "";
    v.contextNote = `Couldn't read the emails: ${err.message}`;
  }
}

// focus: a skill id to scroll to. params (from the tracker's and Shortlist's links): company, role,
// links (job links), and app (an application's key, which interview-prep reads the emails for).
export async function renderSkills(focus, params = new URLSearchParams()) {
  const apps = (await getKV("apps", [])) ?? [];
  const texts = await loadInstructions();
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
    <p class="lead">Instructions your AI agent follows on your computer. Copy one and paste it in; nothing is submitted or sent for you.</p>
    ${beforeSection()}
    ${SECTIONS.map((name) => section(name, apps)).join("")}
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

  // Bring one card's button and preview up to date with what's typed in it.
  const refresh = (s) => {
    const area = root.querySelector(`[data-skill="${s.id}"] .copy-area`);
    const v = values[s.id];
    const text = compose(s, v, texts[s.id]);
    area.querySelector("[data-copy-skill]").disabled = !text;
    area.querySelector("[data-missing]").textContent = texts[s.id]
      ? s.missing?.(v) || "" : "Couldn't load the skill. Reload the page.";
    const note = area.querySelector("[data-note]");
    note.textContent = v.contextNote || "";
    note.hidden = !v.contextNote;
    area.querySelector("details").hidden = !text;
    area.querySelector("pre").textContent = text;
  };
  SKILLS.forEach(refresh);

  root.addEventListener("click", (e) => {
    const button = e.target.closest("[data-copy-skill]");
    if (!button) return;
    const pre = button.closest(".copy-area").querySelector("pre");
    copyText(pre.textContent, button, pre);
  });
  root.addEventListener("input", (e) => {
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
