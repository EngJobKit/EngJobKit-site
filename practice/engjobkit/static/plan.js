// Interview plans (#/plan): say when the interview is and what rounds it has, and get a list for
// each day until then, worked out from your history (coach.js buildPlan). When you use the job
// tracker in this browser, the applications waiting on an assessment or an interview are offered
// here; they're only read, and nothing leaves the browser.

import { $app, api, esc, go, modal, plural, storage, toast, topnav } from "./common.js";
import { TRACKS, addDays, buildPlan, dateOf, dayOf, daysBetween, gather } from "./coach.js";

const ROUNDS = [["coding", "Coding assessment"], ["algo", "Algorithms"], ["design", "System design"], ["behavioral", "Behavioral"], ["tech", "Technology deep dive"]];
const roundName = (r) => ROUNDS.find(([key]) => key === r)[1];
const MINUTES = [30, 45, 60, 90, 120, 180];
const today = () => dayOf(Date.now() / 1000);
const longDay = (day) => dateOf(day).toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric" });

// ---------------------------------------------------------------- the job tracker's applications
const WAITING = { assessment: "Assessment", scheduling: "Scheduling", interviewing: "Interviewing" };

// The tracker keeps them in its own database (jobs/web/store.js). Opening one that doesn't exist
// would create it, so that is called off.
function openTracker() {
  return new Promise((resolve) => {
    try {
      const req = indexedDB.open("engjobkit-jobs");
      req.onupgradeneeded = () => req.transaction.abort();
      req.onsuccess = () => resolve(req.result);
      req.onerror = (e) => { e.preventDefault(); resolve(null); };
    } catch { resolve(null); }
  });
}

// Applications you're waiting to interview for: [{key, company, position, status}].
async function trackerApps() {
  const db = await openTracker();
  if (!db) return [];
  try {
    const store = db.transaction("kv", "readonly").objectStore("kv");
    const [apps, overrides, hidden] = await Promise.all(["apps", "overrides", "hidden"].map((key) => new Promise((resolve, reject) => {
      const req = store.get(key);
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error);
    })));
    return (apps ?? []).map((a) => {
      // A status set by hand holds until a newer email arrives, as in the tracker.
      const own = overrides?.[a.key];
      const status = own && String(own.at ?? "") >= String(a.last_date ?? "") ? own.status : a.status;
      return { key: a.key, company: a.company, position: a.position ?? "", status };
    }).filter((a) => WAITING[a.status] && !hidden?.[a.key]);
  } catch {
    return [];
  } finally {
    db.close();
  }
}

// ---------------------------------------------------------------- the form
// Resolves to whether a plan was saved.
async function editPlan(plan, preset = {}) {
  const v = { company: "", role: "", date: addDays(today(), 14), rounds: ["algo", "design", "behavioral"], minutes: 60, app: null, ...preset, ...plan };
  const values = await modal({
    title: plan ? "Edit plan" : "New interview plan",
    body: `<div class="ai-form">
        <label class="field"><span>Company</span><input data-company maxlength="200" autocomplete="off" value="${esc(v.company)}"></label>
        <label class="field"><span>Role (optional)</span><input data-role maxlength="200" autocomplete="off" value="${esc(v.role)}"></label>
        <label class="field"><span>Interview date (empty if you don't know yet)</span><input type="date" data-date min="${today()}" value="${esc(v.date ?? "")}"></label>
        <fieldset class="lang-picker"><legend>Rounds</legend>
          ${ROUNDS.map(([key, label]) => `<label><input type="checkbox" value="${key}" ${v.rounds.includes(key) ? "checked" : ""}> ${label}</label>`).join("")}</fieldset>
        <label class="field"><span>Practice per day</span><select data-minutes>
          ${[...new Set([...MINUTES, v.minutes])].sort((a, b) => a - b).map((m) => `<option value="${m}" ${m === v.minutes ? "selected" : ""}>${m} minutes</option>`).join("")}</select></label>
      </div>`,
    actions: [{ label: "Cancel", value: null, kind: "ghost" }, { label: "Save", value: "save", kind: "primary" }],
    read: (dialog, value) => value && {
      company: dialog.querySelector("[data-company]").value,
      role: dialog.querySelector("[data-role]").value,
      date: dialog.querySelector("[data-date]").value || null,
      rounds: [...dialog.querySelectorAll('input[type="checkbox"]:checked')].map((c) => c.value),
      minutes: Number(dialog.querySelector("[data-minutes]").value),
      app: v.app,
    },
  });
  if (!values) return false;
  try {
    await (plan ? api("PUT", `/api/plans/${plan.id}`, values) : api("POST", "/api/plans", values));
    return true;
  } catch (err) {
    toast(err.message, "bad");
    return false;
  }
}
const presetOf = (a) => ({
  company: a.company, role: a.position, app: a.key,
  rounds: a.status === "assessment" ? ["coding", "algo"] : ["algo", "design", "behavioral"],
});

// ---------------------------------------------------------------- the page
const KIND = {
  practice: "", mock: '<span class="chip warnc">Mock day: strict mode, no breaks</span>', light: '<span class="chip good">Light day: then rest</span>',
};
// Practice is ticked by your attempts. Reading you tick yourself.
const READ_KEY = "engjobkit-plan-read"; // localStorage: {route: the day you ticked it}
function readRoutes() {
  try { return JSON.parse(storage(READ_KEY) ?? "{}") ?? {}; } catch { return {}; }
}
const checkHtml = (x, live) => (x.study && live
  ? `<button class="plan-check" role="checkbox" aria-checked="${x.done}" aria-label="Done: ${esc(x.title)}" data-read="${esc(x.route)}">${x.done ? "✓" : ""}</button>`
  : `<span class="plan-check" role="img" aria-label="${x.done ? "Done" : "To do"}">${x.done ? "✓" : ""}</span>`);
const itemHtml = (x, live = false) => `<li class="${x.done ? "done" : ""}">
    ${checkHtml(x, live)}
    <div><a href="${x.route}">${esc(x.title)}</a> <span class="faint">${x.study ? "Read" : TRACKS[x.track].name} · ${x.minutes} min</span>
      <div class="dim">${esc(x.why)}</div></div></li>`;

function planHtml(plan, data) {
  const { over, days } = buildPlan(plan, data, Date.now() / 1000);
  const left = plan.date ? daysBetween(today(), plan.date) : null;
  const when = left === null ? "No date yet" : left < 0 ? `Was ${longDay(plan.date)}` : left === 0 ? "Today" : `${longDay(plan.date)}, in ${plural(left, "day")}`;
  const [first, ...rest] = days;
  const body = over ? '<p class="dim">This interview has passed. Set a new date, or delete the plan. Write down what they asked while you remember it.</p>'
    : left === 0 ? `<p>It's today. Read over <a href="#/behavioral">your stories</a>, and skip anything new. Good luck.</p>`
      : `<h3>Today ${KIND[first.kind]}</h3>
        ${first.items.length ? `<ul class="plan-items">${first.items.map((x) => itemHtml(x, true)).join("")}</ul>` : '<p class="dim">Nothing left to schedule.</p>'}
        ${rest.length ? `<details class="plan-rest"><summary>The ${plural(rest.length, "day")} after</summary>${rest.map((d) => `<h3>${longDay(d.day)} ${KIND[d.kind]}
          <span class="faint">${d.minutes} min</span></h3><ul class="plan-items">${d.items.map((x) => itemHtml(x)).join("")}</ul>`).join("")}</details>` : ""}`;
  return `<section class="plan" id="plan-${plan.id}">
    <div class="plan-head"><div><h2>${esc(plan.company)}</h2>
        <p class="dim">${plan.role ? `${esc(plan.role)} · ` : ""}${when} · ${plan.minutes} min a day</p>
        <p>${plan.rounds.map((r) => `<span class="chip">${roundName(r)}</span>`).join(" ")}</p></div>
      <div class="plan-actions"><button class="small" data-edit="${plan.id}">Edit</button>
        <button class="small danger" data-delete="${plan.id}">Delete</button></div></div>
    ${body}
  </section>`;
}

// app: the tracker's key of the application to plan for ("Practice for this" in the tracker).
export async function renderPlans(app) {
  const [{ items: plans }, data, apps] = await Promise.all([api("GET", "/api/plans"), gather(api), trackerApps()]);
  data.read = readRoutes();
  let wanted = null;
  try { wanted = app ? decodeURIComponent(app) : null; } catch { /* a cut-off link: show the page */ }
  const open = plans.filter((p) => !p.date || p.date >= today()).sort((a, b) => (a.date ?? "9999") < (b.date ?? "9999") ? -1 : 1);
  const past = plans.filter((p) => !open.includes(p));
  const unplanned = apps.filter((a) => !plans.some((p) => p.app === a.key));

  $app.innerHTML = `${topnav("plan")}<main class="page">
    <h1>Interview plan</h1>
    <p class="lead">Say when it is and which rounds to expect. Each day's list comes from what you've practiced and
      what you keep missing, and updates as you go.</p>
    ${[...open, ...past].map((p) => planHtml(p, data)).join("")}
    ${unplanned.length ? `<h2 class="section-title">From your job tracker</h2>
      <ul class="plan-apps">${unplanned.map((a, i) => `<li><div><strong>${esc(a.company)}</strong> <span class="dim">${esc(a.position)}</span>
        <span class="chip">${WAITING[a.status]}</span></div><button class="small" data-app="${i}">Plan for this</button></li>`).join("")}</ul>` : ""}
    <p class="overview-actions"><button data-new class="${plans.length ? "" : "primary"}">New plan</button></p>
    ${plans.length || unplanned.length ? "" : `<p class="faint">Using the <a href="../jobs/#/tracker">job tracker</a>? Applications waiting on an assessment or an
      interview show up here. Plans stay in this browser.</p>`}
  </main>`;

  const refresh = () => go("#/plan", { replace: true });
  $app.querySelector("[data-new]").onclick = async () => { if (await editPlan(null)) refresh(); };
  $app.querySelectorAll("[data-app]").forEach((b) => {
    b.onclick = async () => { if (await editPlan(null, presetOf(unplanned[Number(b.dataset.app)]))) refresh(); };
  });
  $app.querySelectorAll("[data-read]").forEach((b) => {
    b.onclick = () => {
      const read = readRoutes();
      if (read[b.dataset.read] === today()) delete read[b.dataset.read]; else read[b.dataset.read] = today();
      storage(READ_KEY, JSON.stringify(read));
      refresh();
    };
  });
  $app.querySelectorAll("[data-edit]").forEach((b) => {
    b.onclick = async () => { if (await editPlan(plans.find((p) => p.id === Number(b.dataset.edit)))) refresh(); };
  });
  $app.querySelectorAll("[data-delete]").forEach((b) => {
    b.onclick = async () => {
      const plan = plans.find((p) => p.id === Number(b.dataset.delete));
      const ok = await modal({
        title: "Delete this plan?",
        body: `<p>The plan for <strong>${esc(plan.company)}</strong> is removed. Your attempts stay in History.</p>`,
        actions: [{ label: "Cancel", value: false, kind: "ghost" }, { label: "Delete", value: true, kind: "danger" }],
      });
      if (ok) { await api("DELETE", `/api/plans/${plan.id}`); refresh(); }
    };
  });

  if (wanted) {
    const planned = plans.find((p) => p.app === wanted);
    const from = unplanned.find((a) => a.key === wanted);
    if (planned) requestAnimationFrame(() => document.getElementById(`plan-${planned.id}`)?.scrollIntoView());
    // After this page is done opening: the dialog waits for you.
    else if (from) setTimeout(async () => { if ($app.querySelector("[data-new]") && await editPlan(null, presetOf(from))) refresh(); });
  }
}
