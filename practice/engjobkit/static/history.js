// The History page: what to do next, your strengths by pattern, what's due for another try, and
// every attempt. The reasoning is coach.js's; this draws it.

import { $app, api, bindHistoryBackup, bindRows, esc, historyBackupSection, plural, rowLink, toast, topnav } from "./common.js";
import { algoHistoryTable } from "./algo.js";
import { behavioralHistoryTable } from "./behavioral.js";
import { codingHistoryTable } from "./coding.js";
import { TRACKS, attempts, dayOf, gather, pacing, schedule, strengthName, strengths, suggestions, weeks } from "./coach.js";
import { designHistoryTable } from "./design.js";

const now = () => Date.now() / 1000;
const trackName = (track) => TRACKS[track].name;

// "Do this next", for the front page and History. Nothing for a first visit: the tracks say it all.
export async function nextUpSection() {
  let data;
  try { data = await gather(api); } catch { return ""; }
  const list = attempts(data);
  if (!list.length) return "";
  const [main, ...others] = suggestions(data, now(), { list });
  if (!main) return "";
  return `<section class="next-up" aria-label="Do this next">
    <div>
      <div class="label">Do this next</div>
      <h2><a href="${main.route}">${esc(main.title)}</a></h2>
      <p>${trackName(main.track)} · ${main.minutes} min. ${esc(main.why)}</p>
    </div>
    <a class="button primary" href="${main.route}">Open it</a>
    ${others.length ? `<p class="next-others">Or: ${others.slice(0, 3).map((x) => `<a href="${x.route}" title="${esc(x.why)}">${esc(x.title)}</a> <span class="faint">${trackName(x.track)}</span>`).join(" · ")}</p>` : ""}
  </section>`;
}

const dueText = (days) => (days >= 1 ? `${plural(Math.floor(days), "day")} overdue` : days >= 0 ? "due today" : `in ${plural(Math.ceil(-days), "day")}`);
const RESULT = { solved: '<span class="pass">✓ in time</span>', late: '<span class="warn">partly, or over time</span>', failed: '<span class="fail">not solved</span>' };

function dueSection(due) {
  if (!due.length) return "";
  const rows = due.slice(0, 8).map((d) => `<tr ${rowLink(d.route)}>
      <td><a href="${d.route}">${esc(d.title)}</a></td><td>${trackName(d.track)}</td><td>${RESULT[d.result]}</td>
      <td class="${d.overdue >= 0 ? "warn" : "dim"}">${dueText(d.overdue)}</td></tr>`).join("");
  return `<h2 class="section-title">Due for another try</h2>
    <p class="dim">Solve one in time and it comes back after 7 days, then 21, 60 and 120. Miss it and it's back within the week.</p>
    <table class="table"><tr><th>Problem</th><th>Kind</th><th>Last time</th><th>Next try</th></tr>${rows}</table>`;
}

function strengthSection(found) {
  const link = (p) => `<a href="#/algo" data-pattern="${esc(p.pattern)}">${esc(p.pattern)}</a>`;
  const started = found.filter((p) => p.score !== null).sort((a, b) => a.score - b.score);
  const untried = found.filter((p) => p.score === null);
  const rows = started.map((p) => {
    const name = strengthName(p.score);
    const width = Math.max(4, Math.round(p.score * 100));
    return `<li>${link(p)}
      <span class="meter" aria-hidden="true"><i class="${{ Strong: "good", "Getting there": "ok" }[name] ?? "low"}" style="width:${width}%"></i></span>
      <span class="dim">${name}</span>
      <span class="faint">${p.solved}/${p.total} solved</span></li>`;
  }).join("");
  return `<h2 class="section-title">Algorithms by pattern</h2>
    <p class="dim">Weakest first. Recent attempts count for more. Pick one to see its problems.</p>
    <ul class="strengths">${rows}</ul>
    ${untried.length ? `<p class="dim">Not tried yet: ${untried.map(link).join(", ")}.</p>` : ""}`;
}

function weekSection(found) {
  if (!found.some((w) => w.minutes)) return "";
  const most = Math.max(60, ...found.map((w) => w.minutes));
  const label = (w) => new Date(w.start * 1000).toLocaleDateString(undefined, { month: "short", day: "numeric" });
  return `<h2 class="section-title">Practice by week</h2>
    <ol class="weeks">${found.map((w) => `<li title="Week of ${dayOf(w.start)}: ${w.minutes} minutes, ${plural(w.attempts, "attempt")}">
      <span class="weeks-value">${w.minutes ? w.minutes : ""}</span>
      <span class="weeks-bar"><i style="height:${w.minutes ? Math.max(3, Math.round((100 * w.minutes) / most)) : 0}%"></i></span>
      <span class="faint">${label(w)}</span></li>`).join("")}</ol>
    <p class="faint">Minutes on the clock in finished sessions, by the Monday each week starts.</p>`;
}

export async function renderHistory() {
  const [data, coding, algo, design, behavioral, next] = await Promise.all([
    gather(api), codingHistoryTable(), algoHistoryTable(), designHistoryTable(), behavioralHistoryTable(), nextUpSection(),
  ]);
  const list = attempts(data);
  const insights = pacing(data);
  $app.innerHTML = `${topnav("history")}<main class="page">
    <h1>History</h1>
    <p class="lead">${list.length ? "How it's going, what to do next, and every attempt." : "Your attempts, and what to practice next, show up here after your first session."}</p>
    ${next}
    ${list.length ? `${dueSection(schedule(data, now(), list))}
      ${list.some((a) => a.track === "algo") ? strengthSection(strengths(data, now(), list)) : ""}
      ${insights.length ? `<h2 class="section-title">Your pace</h2><ul class="insights">${insights.map((x) => `<li><strong>${trackName(x.track)}:</strong> ${esc(x.text)}</li>`).join("")}</ul>` : ""}
      ${weekSection(weeks(data, now(), 8, list))}` : ""}
    <h2 class="section-title">Coding</h2>
    ${coding}
    <h2 class="section-title">Algorithms</h2>
    ${algo}
    <h2 class="section-title">System design</h2>
    ${design}
    <h2 class="section-title">Behavioral</h2>
    ${behavioral}
    ${historyBackupSection()}
  </main>`;
  bindRows();
  // A pattern opens the problem list, filtered to it.
  $app.querySelectorAll("[data-pattern]").forEach((a) => a.addEventListener("click", () => {
    try {
      localStorage.setItem("engjobkit-algo-pattern", a.dataset.pattern);
      for (const key of ["difficulty", "status"]) localStorage.removeItem(`engjobkit-algo-${key}`);
    } catch { toast("This browser won't keep the filter: pick the pattern in the list."); }
  }));
  bindHistoryBackup(renderHistory);
}
