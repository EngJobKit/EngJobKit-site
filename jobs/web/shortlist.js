// Shortlist: where you upload what the Find open positions skill saved, then go through it: save the
// postings worth applying to, dismiss the rest and hand the saved ones to the job-apply skill. Jobs
// your tracker has an application for move to their own list. The skill does the searching; this page
// cleans what it saved, merges it with earlier uploads and charts it below the list.

import {
  FITS, LISTS, SOURCES, WORKPLACES, applicationIndex, appliedTo, byRank, filterPostings, forMerge, idsOf, listOf, money,
  newIds, perDay, readPostingsFile, refDay, salaryBins, searchesIn, setMark, summary, topCompanies, workplaceCounts,
} from "./shortlist-data.js";
import { py } from "./python.js";
import { getKV, setKV } from "./store.js";
import { ago, esc, fmtDay, fmtFull, mount, plural, toast, topnav } from "./ui.js";

// Series colours, checked for colour-blind separation on the panel surface.
const COLOR = { linkedin: "#4f8cff", indeed: "#e07a35" };
const DAY_OPTIONS = [[0, "Any time"], [1, "Last day"], [3, "Last 3 days"], [7, "Last week"], [14, "Last 2 weeks"]];
const EMPTY = {
  review: ["Nothing left to review", "Upload newer results, or look through the other lists."],
  saved: ["Nothing saved yet", "Press Save on a posting you may apply to."],
  applied: ["No applications here", "Jobs your tracker has an application for show up here."],
  dismissed: ["Nothing dismissed", "Postings you dismiss show up here, and you can restore them."],
};
const START = { list: "review", q: "", source: "all", workplace: "all", days: 0 };
const view = { ...START, open: new Set() }; // kept while the page is open; open: the sections unfolded
let onResize = null;

// Returns a cleanup for the router.
export async function renderShortlist() {
  if (onResize) removeEventListener("resize", onResize);
  onResize = null;
  // "finder" holds the postings: the key keeps the page's first name, so earlier uploads still load
  const stored = await getKV("finder");
  let marks = (await getKV("marks", {})) ?? {};
  const hidden = (await getKV("hidden", {})) ?? {}; // rows you told the tracker aren't applications
  const index = applicationIndex(((await getKV("apps", [])) ?? []).filter((a) => !hidden[a.key]));
  const has = !!stored?.file?.postings?.length;
  const root = mount(`${topnav("skills")}<main class="page jobs">
    <h1>Shortlist</h1>
    <p class="lead">Upload the results the <a href="#/skills/job-find">Find open positions</a> skill saved, then save the
      postings worth applying to and dismiss the rest. The best fit to your resume comes first, then the newest, then
      the highest pay. Everything stays in this browser.</p>
    <div class="actions">
      <label class="button-like primary"><span>Upload results</span><input type="file" id="upload-results" accept=".json,application/json" multiple hidden></label>
      ${!has || stored.sample ? "<button data-sample>Load sample</button>" : ""}
      ${stored ? "<button data-clear>Clear</button>" : ""}
    </div>
    <div id="shortlist-body" class="stack"></div>
    <div class="viz-tip" role="tooltip" hidden></div>
  </main>`);
  const body = root.querySelector("#shortlist-body");
  const tip = root.querySelector(".viz-tip");

  const save = async (value) => {
    await setKV("finder", { ...value, imported_at: new Date().toISOString() });
    Object.assign(view, START);
    if (root.isConnected) await renderShortlist(); // not if you've moved to another page meanwhile
  };
  const readJson = async (f) => {
    try {
      return JSON.parse(await f.text());
    } catch {
      throw new Error(`${f.name} isn't JSON.`);
    }
  };
  // Searches the skill saved are added to your postings (but not to the sample's). A postings.json,
  // which is already merged, takes their place.
  const upload = async (files) => {
    const read = await Promise.all(files.map(readJson));
    const searches = read.flatMap((d) => searchesIn(d) ?? []);
    const whole = read.filter((d) => !searchesIn(d));
    if (whole.length > 1) throw new Error("Choose one postings.json at a time.");
    const before = stored && !stored.sample ? stored.file : null;
    let file = whole.length ? readPostingsFile(whole[0]) : before;
    let added = "";
    if (searches.length) {
      const out = await py("add_postings", { data: file && forMerge(file), searches });
      if (out.error) throw new Error(out.error);
      file = readPostingsFile(out.data);
      added = `Added ${plural(out.counts.new, "new posting")}. `;
    }
    // An upload with nothing new in it (the same file again, say) leaves the "New" tags as they were.
    const fresh = newIds(before, file);
    await save({ file, name: files.map((f) => f.name).join(", "), sample: false,
      fresh: fresh.length || !before ? fresh : stored.fresh ?? [] });
    toast(`${added}${plural(file.postings.length, "posting")} in all.`, "good");
  };
  const input = root.querySelector("#upload-results");
  input.onchange = async () => {
    const files = [...input.files];
    input.value = "";
    if (!files.length) return;
    const label = input.previousElementSibling;
    input.disabled = true;
    label.textContent = "Reading…"; // Python takes a few seconds to start, longer the first time
    try {
      await upload(files);
    } catch (err) {
      toast(err.message, "bad");
    } finally {
      input.disabled = false;
      label.textContent = "Upload results";
    }
  };
  root.querySelector("[data-sample]")?.addEventListener("click", async () => {
    try {
      const res = await fetch("sample-postings.json", { cache: "no-cache" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      await save({ file: readPostingsFile(await res.json()), name: "sample", sample: true });
    } catch (err) {
      toast(`Couldn't load the sample: ${err.message}`, "bad");
    }
  });
  root.querySelector("[data-clear]")?.addEventListener("click", async () => {
    if (!confirm("Remove the uploaded postings from this browser? What you saved or dismissed is remembered if you upload them again.")) return;
    await setKV("finder", null);
    renderShortlist();
  });

  if (!has) {
    body.innerHTML = `<div class="panel empty-state"><strong>No postings yet</strong>
      <p>Run <a href="#/skills/job-find">Find open positions</a> with your AI agent, then upload the
        file it saves in <code>postings-raw/</code>. Or load the sample to try the page.</p></div>`;
    return;
  }

  const { file } = stored;
  const ref = refDay(file);
  const fresh = new Set(stored.fresh ?? []);
  const isNew = (p) => idsOf(p).some((id) => fresh.has(id));
  const draw = () => {
    const list = new Map(file.postings.map((p) => [p, listOf(p, marks, index)]));
    const inList = file.postings.filter((p) => list.get(p) === view.list);
    const matching = filterPostings(file.postings, { ...view, ref }); // whichever list they're in
    const shown = matching.filter((p) => list.get(p) === view.list).sort(byRank);
    const newCount = file.postings.filter(isNew).length;
    // Charts are drawn at their on-screen width (panel padding is 20px a side; two columns above 760px).
    const full = Math.max(280, body.clientWidth - 42);
    const half = innerWidth > 760 ? Math.max(280, (body.clientWidth - 12) / 2 - 42) : full;
    body.innerHTML = `
      ${stored.sample ? '<div class="callout info">Sample data from fictional companies. Uploading your own results replaces it.</div>' : ""}
      <p class="dim small">Last search ${esc(fmtFull(ref))} · ${file.searches.length} ${file.searches.length === 1 ? "search" : "searches"} ·
        ${plural(file.postings.length, "posting")}${newCount ? ` · ${newCount} new in your latest upload` : ""}</p>
      ${listTabs(file.postings, matching, list)}
      ${filters(inList, ref)}
      ${applySaved(shown)}
      ${shown.length ? table(shown, list, index, isNew) : emptyList(inList.length)}
      ${charts(matching, ref, full, half)}
      ${searchesRun(file.searches)}`;
  };
  draw();

  // Save, Dismiss and the like: the row leaves the list, and focus moves to the one that takes its place.
  const mark = async (button) => {
    const p = file.postings.find((x) => x.id === button.dataset.id);
    const at = [...body.querySelectorAll(".postings tbody tr")].indexOf(button.closest("tr"));
    const value = button.dataset.mark;
    marks = setMark(marks, p, value);
    draw();
    const rows = body.querySelectorAll(".postings tbody tr");
    const next = rows[Math.min(at, rows.length - 1)];
    (next?.querySelector(`[data-mark="${value}"]`) ?? body.querySelector('[data-filter="list"][aria-pressed="true"]'))
      ?.focus({ preventScroll: true });
    try {
      await setKV("marks", marks);
    } catch (err) {
      toast(`Couldn't save that: ${err.message}`, "bad");
    }
  };

  // Lists and filters: chips and the posted-within menu redraw everything; the search box keeps its focus.
  body.addEventListener("click", (e) => {
    const button = e.target.closest("[data-mark]");
    if (button) return mark(button);
    const chip = e.target.closest("[data-filter]");
    if (chip) {
      view[chip.dataset.filter] = chip.dataset.value;
      return draw();
    }
    const co = e.target.closest("[data-company]");
    if (co) {
      view.q = view.q === co.dataset.company ? "" : co.dataset.company;
      draw();
      body.querySelector("#shortlist-q")?.focus();
    }
  });
  body.addEventListener("change", (e) => {
    if (e.target.id === "shortlist-days") { view.days = Number(e.target.value); draw(); }
  });
  body.addEventListener("input", (e) => {
    if (e.target.id !== "shortlist-q") return;
    view.q = e.target.value;
    draw();
    const q = body.querySelector("#shortlist-q");
    q.focus();
    q.setSelectionRange(q.value.length, q.value.length);
  });
  // remember which sections are unfolded, so a redraw doesn't fold them ("toggle" doesn't bubble)
  body.addEventListener("toggle", (e) => {
    const name = e.target.dataset.section;
    if (name) view.open[e.target.open ? "add" : "delete"](name);
  }, true);

  // One tooltip for every chart mark: anything with data-tip.
  body.addEventListener("pointermove", (e) => {
    const t = e.target.closest("[data-tip]");
    if (!t) { tip.hidden = true; return; }
    tip.textContent = t.dataset.tip;
    tip.hidden = false;
    const x = Math.min(e.clientX + 14, innerWidth - tip.offsetWidth - 8);
    const y = e.clientY + 16 + tip.offsetHeight > innerHeight ? e.clientY - tip.offsetHeight - 10 : e.clientY + 16;
    tip.style.transform = `translate(${x}px, ${y}px)`;
  });
  body.addEventListener("pointerleave", () => { tip.hidden = true; });

  let wide = body.clientWidth;
  onResize = () => { if (Math.abs(body.clientWidth - wide) > 24) { wide = body.clientWidth; draw(); } };
  addEventListener("resize", onResize);
  return () => { removeEventListener("resize", onResize); onResize = null; };
}

// ---------------------------------------------------------------- pieces

function chips(name, options) {
  return options.map(([value, label, n, color]) => `<button class="chipf" data-filter="${name}" data-value="${esc(value)}"
    aria-pressed="${String(view[name]) === String(value)}">${color ? `<span class="dot" style="--c:${color}"></span>` : ""}<span>${esc(label)}</span>${n == null ? "" : `<span class="n">${n}</span>`}</button>`).join("");
}

// To review and Saved are always offered; the others once there's something in them.
function listTabs(all, matching, list) {
  const count = (postings, key) => postings.filter((p) => list.get(p) === key).length;
  const keys = Object.keys(LISTS).filter((k) => k === "review" || k === "saved" || k === view.list || count(all, k));
  return `<nav class="strip lists" aria-label="Lists">${chips("list", keys.map((k) => [k, LISTS[k], count(matching, k)]))}</nav>`;
}

function filters(inList, ref) {
  const inWindow = filterPostings(inList, { days: view.days, ref });
  const bySource = Object.keys(SOURCES).map((k) => [k, SOURCES[k], inWindow.filter((p) => p.source === k).length, COLOR[k]]);
  const byPlace = workplaceCounts(inWindow).filter((w) => w.count || view.workplace === w.key).map((w) => [w.key, w.label, w.count]);
  return `<div class="shortlist-filters">
    <div class="toolbar">
      <input type="search" id="shortlist-q" placeholder="Search title, company or location" value="${esc(view.q)}" aria-label="Search postings">
      <label class="dim">Posted <select id="shortlist-days">${DAY_OPTIONS.map(([d, l]) => `<option value="${d}" ${view.days === d ? "selected" : ""}>${l}</option>`).join("")}</select></label>
    </div>
    <nav class="strip" aria-label="Filter by source">${chips("source", [["all", "All sources", inWindow.length], ...bySource])}</nav>
    <nav class="strip" aria-label="Filter by workplace">${chips("workplace", [["all", "Any workplace"], ...byPlace])}</nav>
  </div>`;
}

const applyLink = (links) => `#/skills/job-apply?${new URLSearchParams({ links: links.join("\n") })}`;

// On the Saved list, one button hands every posting shown to the job-apply skill.
function applySaved(shown) {
  const links = shown.map((p) => p.url).filter(Boolean);
  if (view.list !== "saved" || !links.length) return "";
  return `<div class="actions"><a class="button-like primary" href="${applyLink(links)}">Apply skill for ${links.length === 1 ? "this posting" : `these ${links.length}`}</a></div>`;
}

function emptyList(size) {
  const [title, text] = size ? ["Nothing matches", "Try a different search or filter."] : EMPTY[view.list];
  return `<div class="panel empty-state"><strong>${title}</strong><p>${text}</p></div>`;
}

function table(shown, list, index, isNew) {
  const rows = shown.map((p) => {
    const link = p.url ? `<a href="${esc(p.url)}" target="_blank" rel="noopener">${esc(p.title)}</a>` : esc(p.title);
    const also = p.also_on.length ? ` + ${p.also_on.map((x) => SOURCES[x.split(":")[0]]).join(", ")}` : "";
    const applied = appliedTo(p, index);
    const where = list.get(p);
    const button = (value, label) => `<button class="small" data-mark="${value}" data-id="${esc(p.id)}">${label}</button>`;
    const apply = p.url ? `<a class="button-like small" href="${esc(applyLink([p.url]))}">Apply skill</a>` : "";
    const actions = {
      review: [button("saved", "Save"), button("dismissed", "Dismiss"), apply],
      saved: [button("", "Unsave"), button("dismissed", "Dismiss"), apply],
      applied: [],
      dismissed: [button("", "Restore")],
    }[where];
    return `<tr>
      <td class="t-role">${isNew(p) ? '<span class="tag new">New</span> ' : ""}${link}${p.fit ? ` <span class="tag">${FITS[p.fit]}</span>` : ""}${p.easy_apply ? ' <span class="tag">Easy apply</span>' : ""}
        <span class="t-source"><span class="dot" style="--c:${COLOR[p.source]}"></span>${SOURCES[p.source]}${also}</span></td>
      <td>${esc(p.company)}${applied === "role" ? ' <span class="tag on">Applied</span>' : applied ? ' <span class="tag">Applied at company</span>' : ""}</td>
      <td>${p.location ? `${esc(p.location)}${p.workplace ? `<span class="dim"> · ${WORKPLACES[p.workplace]}</span>` : ""}` : esc(p.workplace ? WORKPLACES[p.workplace] : "–")}</td>
      <td class="mono">${p.salary_min ? esc(p.salary_min === p.salary_max ? money(p.salary_min) : `${money(p.salary_min)}–${money(p.salary_max)}`) : '<span class="dim">–</span>'}</td>
      <td class="mono" title="${esc(p.posted_text)}">${p.posted ? `${esc(fmtDay(p.posted))} <span class="dim">${esc(ago(p.posted))}</span>` : esc(p.posted_text || "–")}</td>
      <td class="t-acts"><div class="row-acts">${actions.join("")}</div></td></tr>`;
  }).join("");
  return `<div class="ledger table-wrap"><table class="postings">
    <thead><tr><th>Role</th><th>Company</th><th>Location</th><th>Pay / yr</th><th>Posted</th><th></th></tr></thead>
    <tbody>${rows}</tbody></table></div>`;
}

// ---------------------------------------------------------------- charts

function kpis(shown, ref) {
  const s = summary(shown, ref);
  const pct = (n, d) => (d ? `${Math.round((n / d) * 100)}%` : "–");
  const tile = (label, value, sub = "") => `<div class="kpi"><span class="kpi-label">${label}</span><b>${value}</b>${sub ? `<span class="kpi-sub">${sub}</span>` : ""}</div>`;
  return `<div class="kpi-row">
    ${tile("Postings", s.total)}
    ${tile("Posted in the last day", s.lastDay, `by ${esc(fmtFull(ref))}`)}
    ${tile("Companies", s.companies)}
    ${tile("List pay", pct(s.withSalary, s.total), `${s.withSalary} of ${s.total}`)}
    ${tile("Remote", pct(s.remote, s.workplaceStated), `of ${s.workplaceStated} that say`)}
  </div>`;
}

// A bar with rounded data-end corners (top for columns, right for rows), square on the baseline.
function topRounded(x, y, w, h, r) {
  r = Math.min(r, w / 2, h);
  return `M${x},${y + h}V${y + r}Q${x},${y} ${x + r},${y}H${x + w - r}Q${x + w},${y} ${x + w},${y + r}V${y + h}Z`;
}
const f1 = (n) => n.toFixed(1);

function columns({ rows, width, height = 220, label, valueOf, segments, tipOf, ariaLabel }) {
  width = Math.round(width);
  const left = 34, right = 12, top = 22, bottom = 34;
  const plotW = width - left - right, plotH = height - top - bottom;
  const max = Math.max(1, ...rows.map(valueOf));
  const step = plotW / rows.length, barW = Math.max(2, Math.min(44, step * 0.66));
  const ticks = Math.min(max, 4);
  let svg = `<svg class="chart" viewBox="0 0 ${width} ${height}" role="img" aria-label="${esc(ariaLabel)}">`;
  for (let i = 0; i <= ticks; i++) {
    const v = Math.round((i / ticks) * max);
    const y = top + plotH - (v / max) * plotH;
    svg += `<line class="chart-grid" x1="${left}" y1="${f1(y)}" x2="${width - right}" y2="${f1(y)}"></line><text x="${left - 8}" y="${f1(y + 4)}" text-anchor="end">${v}</text>`;
  }
  const labelStep = Math.max(1, Math.ceil(rows.length / Math.max(2, Math.floor(plotW / 64))));
  rows.forEach((r, i) => {
    const x = left + i * step + (step - barW) / 2;
    let base = top + plotH;
    const parts = segments(r).filter(([n]) => n > 0);
    parts.forEach(([n, color], j) => {
      const h = (n / max) * plotH - (j > 0 ? 2 : 0); // 2px surface gap between stacked segments
      const y = base - (j > 0 ? 2 : 0) - h;
      const last = j === parts.length - 1;
      svg += last ? `<path d="${topRounded(x, y, barW, h, 4)}" fill="${color}"></path>`
        : `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(barW)}" height="${f1(h)}" fill="${color}"></rect>`;
      base = y;
    });
    const total = valueOf(r);
    if (total && step >= 16) svg += `<text class="chart-value" x="${f1(x + barW / 2)}" y="${f1(Math.max(top + 8, base - 6))}">${total}</text>`;
    // every labelStep-th column, and always the last, minus a regular label too close to it
    const lastI = rows.length - 1;
    if (i === lastI || (i % labelStep === 0 && lastI - i >= labelStep)) svg += `<text class="chart-date" x="${f1(x + barW / 2)}" y="${height - 10}">${esc(label(r))}</text>`;
    // hit target: the whole column, wider than the bar
    svg += `<rect class="hit" x="${f1(left + i * step)}" y="${top}" width="${f1(step)}" height="${plotH}" data-tip="${esc(tipOf(r))}"></rect>`;
  });
  return `${svg}</svg>`;
}

function dayChart(shown, ref, width) {
  const rows = perDay(shown, ref);
  const undated = shown.filter((p) => !p.posted).length;
  const legend = Object.keys(SOURCES).map((k) => `<span class="legend-item"><i style="background:${COLOR[k]}"></i>${SOURCES[k]}</span>`).join("");
  const head = `<div class="chart-head"><h2>Postings by day</h2><div class="legend">${legend}</div></div>`;
  if (!rows.length) return `${head}<div class="chart-empty">No posting dates to chart</div>`;
  const svg = columns({
    rows, width, ariaLabel: "Postings per day, LinkedIn and Indeed stacked",
    label: (r) => fmtDay(r.day), valueOf: (r) => r.linkedin + r.indeed,
    segments: (r) => [[r.linkedin, COLOR.linkedin], [r.indeed, COLOR.indeed]],
    tipOf: (r) => `${fmtFull(r.day)}: ${r.linkedin} LinkedIn, ${r.indeed} Indeed`,
  });
  return `${head}${svg}<p class="dim small">By the date each posting went up${undated ? `; ${undated} without a date aren't shown` : ""}.</p>`;
}

function companyBars(shown) {
  const top = topCompanies(shown, 10);
  const head = "<div class=\"chart-head\"><h2>Companies posting most</h2></div>";
  if (!top.length) return `${head}<div class="chart-empty">No postings match</div>`;
  const max = top[0].count;
  return `${head}<div class="hbars">${top.map((c) => `<button class="hbar" data-company="${esc(c.company)}"
      aria-pressed="${view.q === c.company}" data-tip="${esc(`${c.company}: ${plural(c.count, "posting")}. Click to filter.`)}">
      <span class="hbar-name">${esc(c.company)}</span>
      <span class="hbar-track"><i style="width:${((c.count / max) * 100).toFixed(1)}%"></i></span>
      <span class="hbar-n">${c.count}</span></button>`).join("")}</div>`;
}

function salaryChart(shown, width) {
  const bins = salaryBins(shown);
  const head = "<div class=\"chart-head\"><h2>Advertised pay</h2></div>";
  if (!bins.length) return `${head}<div class="chart-empty">No pay listed in these postings</div>`;
  const listed = bins.reduce((n, b) => n + b.count, 0);
  const svg = columns({
    rows: bins, width, height: 200, ariaLabel: "Postings by advertised annual pay",
    label: (b) => money(b.lo), valueOf: (b) => b.count, segments: (b) => [[b.count, "var(--accent)"]],
    tipOf: (b) => `${plural(b.count, "posting")}: ${money(b.lo)}–${money(b.hi)} a year`,
  });
  return `${head}${svg}<p class="dim small">${listed} of ${shown.length} list pay. Midpoint of each range, per year;
    hourly pay counts as 2,080 hours.</p>`;
}

// Folded away until asked for. They count every posting that matches the filters, in any list.
function charts(matching, ref, full, half) {
  return `<details class="stats" data-section="charts" ${view.open.has("charts") ? "open" : ""}>
    <summary>Charts of these search results</summary>
    <div class="stack">
      ${kpis(matching, ref)}
      <section class="panel chart-panel">${dayChart(matching, ref, full)}</section>
      <div class="two-col">
        <section class="panel">${companyBars(matching)}</section>
        <section class="panel">${salaryChart(matching, half)}</section>
      </div>
    </div></details>`;
}

function searchesRun(searches) {
  if (!searches.length) return "";
  const li = searches.map((s) => `<li><span class="dot" style="--c:${COLOR[s.source]}"></span>${SOURCES[s.source]} ·
    ${esc(s.query || "any role")} · ${esc(s.remote ? "remote" : s.location || "anywhere")}${s.days ? ` · last ${plural(s.days, "day")}` : ""}
    · ${s.found == null ? "" : plural(s.found, "result")}${s.note ? ` <span class="warn-text">${esc(s.note)}</span>` : ""}
    <span class="dim">${esc(s.ran_at ? new Date(s.ran_at).toLocaleString(undefined, { month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }) : "")}</span></li>`).join("");
  return `<details class="panel searches" data-section="searches" ${view.open.has("searches") ? "open" : ""}><summary>Searches run (${searches.length})</summary><ul>${li}</ul></details>`;
}
