// What to practice next, worked out from your history: how strong you are in each pattern, which
// problems are due for another try, where the clock beats you, and a day-by-day plan up to an
// interview. Pure functions over the API's lists (no DOM), so tests/js/coach.test.mjs runs them
// in Node.
//
// Retries follow spaced repetition: solve something in time and it comes back after 7, then 21,
// 60 and 120 days; run over time or fail and it comes back within days.

const DAY = 86400;
export const TRACKS = {
  coding: { name: "Coding assessment", minutes: 90 },
  algo: { name: "Algorithms" },
  design: { name: "System design", minutes: 45 },
  behavioral: { name: "Behavioral", minutes: 7 },
};
const REVIEW_MINUTES = 10; // reading the review afterwards
const SOLVED_AGAIN = [7, 21, 60, 120]; // days, by how many times in a row you solved it in time
const RETRY = { // days after a miss
  coding: { late: 5, failed: 3 }, algo: { late: 3, failed: 1 },
  design: { late: 7, failed: 4 }, behavioral: { late: 5, failed: 2 },
};
const LEVEL = { Easy: 0, Medium: 1, Hard: 2 };

// Everything the coach reads. `api` is common.js's.
export async function gather(api) {
  const get = (path) => api("GET", path);
  const [coding, codingPast, algo, algoPast, design, designPast, behavioral, behavioralPast, algoPages, designPages, techPages] = await Promise.all([
    get("/api/problems"), get("/api/history"), get("/api/algo/problems"), get("/api/algo/history"),
    get("/api/design/questions"), get("/api/design/history"), get("/api/behavioral/questions"), get("/api/behavioral/history"),
    get("/api/algo/foundations"), get("/api/design/foundations"), get("/api/tech/pages"),
  ]);
  return {
    items: {
      coding: coding.problems, algo: algo.problems, design: design.questions, behavioral: behavioral.questions,
    },
    sessions: {
      coding: codingPast.sessions, algo: algoPast.sessions, design: designPast.sessions, behavioral: behavioralPast.sessions,
    },
    patterns: algo.patterns,
    pages: { algo: algoPages.pages, design: designPages.pages, tech: techPages.pages },
  };
}

// ---------------------------------------------------------------- attempts
const graded = (score) => (score == null ? null : score >= 0.7 ? "solved" : score >= 0.4 ? "late" : "failed");
const ratio = (score) => (score?.total ? score.done / score.total : null);

// Every finished attempt, oldest first: {track, id, at, seconds, score (0 to 1, null when you
// haven't reviewed it), result: "solved" (in time) | "late" (over time, or in part) | "failed"}.
// One you gave up within a minute doesn't count.
export function attempts({ sessions }) {
  const out = [];
  const add = (track, id, s, score, result) => {
    if (s.status === "active" || (s.elapsed < 60 && result !== "solved")) return;
    out.push({ track, id, at: s.started_at, seconds: s.elapsed, score, result });
  };
  for (const s of sessions.coding) {
    add("coding", s.problem_id, s, s.timed_levels / 4, s.timed_levels === 4 ? "solved" : s.final_levels === 4 || s.timed_levels === 3 ? "late" : "failed");
  }
  for (const s of sessions.algo) {
    add("algo", s.problem_id, s, s.timed.solved ? 1 : s.final.solved ? 0.6 : 0.2 * (s.final.best ? s.final.best.passed / s.final.best.total : 0),
      s.timed.solved ? "solved" : s.final.solved ? "late" : "failed");
  }
  for (const s of sessions.design) add("design", s.question_id, s, ratio(s.score), graded(ratio(s.score)));
  for (const s of sessions.behavioral) {
    const each = { ...s, elapsed: s.elapsed / s.question_ids.length };
    for (const id of s.question_ids) add("behavioral", id, each, ratio(s.score), graded(ratio(s.score)));
  }
  return out.sort((a, b) => a.at - b.at);
}

const routeOf = (track, id) => ({ coding: "#/problem/", algo: "#/algo/problem/", design: "#/design/question/", behavioral: "#/behavioral/question/" })[track] + id;
const minutesOf = (track, item) => (track === "algo" ? item.minutes : TRACKS[track].minutes);
const describe = (data, track, id) => {
  const item = data.items[track].find((x) => x.id === id);
  return item && { track, id, title: item.title, minutes: minutesOf(track, item), route: routeOf(track, id), item };
};

// ---------------------------------------------------------------- due for another try
// [{track, id, title, minutes, route, result, at, due, overdue (days)}], the most overdue first.
// Includes what isn't due yet: `overdue` is negative then.
export function schedule(data, now, list = attempts(data)) {
  const byItem = new Map();
  for (const a of list) {
    if (!a.result) continue;
    const key = `${a.track}/${a.id}`;
    byItem.set(key, [...(byItem.get(key) ?? []), a]);
  }
  const out = [];
  for (const tries of byItem.values()) {
    const last = tries.at(-1);
    const found = describe(data, last.track, last.id);
    if (!found) continue; // a problem that's no longer here
    let streak = 0;
    while (streak < tries.length && tries[tries.length - 1 - streak].result === "solved") streak += 1;
    const days = streak ? SOLVED_AGAIN[Math.min(streak, SOLVED_AGAIN.length) - 1] : RETRY[last.track][last.result];
    const due = last.at + days * DAY;
    out.push({ ...found, result: last.result, at: last.at, due, overdue: (now - due) / DAY });
  }
  return out.sort((a, b) => b.overdue - a.overdue);
}

// ---------------------------------------------------------------- strength by pattern
// Algorithms by pattern: {pattern, total, tried, solved, score}. The score is an average of your
// attempts that counts recent ones more (half as much every 30 days) and starts from a guess of
// 0.4 worth one attempt, so a single lucky solve doesn't read as mastery. null: never tried.
export function strengths(data, now, list = attempts(data)) {
  const tries = list.filter((a) => a.track === "algo");
  return data.patterns.map((pattern) => {
    const problems = data.items.algo.filter((p) => p.patterns.includes(pattern));
    const ids = new Set(problems.map((p) => p.id));
    const mine = tries.filter((a) => ids.has(a.id));
    let weight = 1;
    let sum = 0.4;
    for (const a of mine) {
      const w = 0.5 ** ((now - a.at) / (30 * DAY));
      weight += w;
      sum += w * a.score;
    }
    return {
      pattern, total: problems.length, tried: new Set(mine.map((a) => a.id)).size,
      solved: new Set(mine.filter((a) => a.result !== "failed").map((a) => a.id)).size,
      score: mine.length ? sum / weight : null,
    };
  }).filter((p) => p.total);
}
// One in-time solve is "Getting there", two are "Strong"; one failure is "Needs work".
const STRONG = 0.75;
const WEAK = 0.5;
export const strengthName = (score) => (score === null ? "New" : score >= STRONG ? "Strong" : score >= WEAK ? "Getting there" : "Needs work");

// ---------------------------------------------------------------- what to do next
const ago = (days) => (days < 1 ? "today" : days < 2 ? "yesterday" : `${Math.floor(days)} days ago`);
const MISSED = { late: { algo: "ran over time", coding: "didn't finish in time", design: "covered part of it", behavioral: "covered part of it" }, failed: { algo: "didn't solve it", coding: "didn't finish it", design: "missed most of it", behavioral: "missed most of it" } };

// Suggestions, the best first, no two of the same track until each has one:
// {track, id, title, minutes, route, why}.
export function suggestions(data, now, { tracks = Object.keys(TRACKS), list = attempts(data) } = {}) {
  const tried = new Set(list.map((a) => `${a.track}/${a.id}`));
  const found = [];
  const add = (priority, item, why) => { if (item) found.push({ priority, ...item, why }); };

  for (const d of schedule(data, now, list)) {
    if (d.overdue < 0) continue;
    const when = ago((now - d.at) / DAY);
    add(100 + Math.min(30, d.overdue) + (d.result === "solved" ? 0 : 20), d, d.result === "solved"
      ? `You solved it ${when}. Do it again to check it stuck.`
      : `You ${MISSED[d.result][d.track]} ${when}. It's due for another try.`);
  }
  // Algorithms: the weakest pattern you've started, then patterns you haven't, easiest first.
  const fresh = data.items.algo.filter((p) => !tried.has(`algo/${p.id}`)).sort((a, b) => LEVEL[a.difficulty] - LEVEL[b.difficulty] || a.number - b.number);
  const byPattern = strengths(data, now, list);
  for (const { pattern, score } of byPattern) {
    const next = fresh.find((p) => p.patterns.includes(pattern));
    if (!next || score === null || score >= STRONG) continue;
    if (score < WEAK) add(60 + (WEAK - score) * 40, describe(data, "algo", next.id), `${pattern} is one of your weaker patterns.`);
    else add(48, describe(data, "algo", next.id), `One more in ${pattern.toLowerCase()}, to make it stick.`);
  }
  const started = byPattern.some((p) => p.score !== null);
  const untouched = fresh.find((p) => byPattern.some((x) => x.score === null && p.patterns.includes(x.pattern)));
  if (untouched) {
    const pattern = byPattern.find((x) => x.score === null && untouched.patterns.includes(x.pattern)).pattern;
    add(started ? 50 : 45, describe(data, "algo", untouched.id), started
      ? `You haven't tried ${pattern} yet.` : `A ${untouched.minutes}-minute start, with an explained solution afterwards.`);
  } else if (fresh.length) add(30, describe(data, "algo", fresh[0].id), "You haven't tried this one.");
  // The other tracks: something new, sooner the longer you've left the track alone.
  for (const track of ["coding", "design", "behavioral"]) {
    const next = data.items[track].find((x) => !tried.has(`${track}/${x.id}`));
    if (!next) continue;
    const last = list.filter((a) => a.track === track).at(-1);
    add(last ? 30 + Math.min(15, (now - last.at) / DAY) : 40, describe(data, track, next.id), last
      ? `Your last ${TRACKS[track].name.toLowerCase()} session was ${ago((now - last.at) / DAY)}.`
      : `You haven't tried a ${TRACKS[track].name.toLowerCase()} session yet.`);
  }

  found.sort((a, b) => b.priority - a.priority);
  const seen = new Set();
  const unique = found.filter((x) => tracks.includes(x.track) && !seen.has(x.route) && seen.add(x.route));
  const first = unique.filter((x, i) => unique.findIndex((y) => y.track === x.track) === i);
  return [...first, ...unique.filter((x) => !first.includes(x))].map(({ priority, item, ...x }) => x);
}

// ---------------------------------------------------------------- the clock
const median = (xs) => { const s = [...xs].sort((a, b) => a - b); return s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2; };
const mins = (seconds) => Math.round(seconds / 60);

// What your timings say, as sentences; needs a few attempts to say anything.
export function pacing({ sessions, items }) {
  const out = [];
  const done = sessions.coding.filter((s) => s.status !== "active");
  const levels = [1, 2, 3, 4].map((level) => {
    const splits = done.map((s) => s.levels?.[level - 1]?.split).filter((x) => x != null);
    const targets = done[0]?.levels ?? [];
    const target = targets[level - 1] ? targets[level - 1].target - (targets[level - 2]?.target ?? 0) : 0;
    return { level, n: splits.length, time: splits.length ? median(splits) : 0, target };
  }).filter((l) => l.n >= 2 && l.time - l.target > 120).sort((a, b) => (b.time - b.target) - (a.time - a.target));
  if (levels.length) out.push({ track: "coding", text: `Level ${levels[0].level} takes you about ${mins(levels[0].time)} minutes; the 90-minute pace allows ${mins(levels[0].target)}.` });

  const algo = sessions.algo.filter((s) => s.status !== "active" && items.algo.some((p) => p.id === s.problem_id));
  const late = algo.filter((s) => s.final.solved && !s.timed.solved);
  const solved = algo.filter((s) => s.timed.solved);
  if (late.length >= 2) {
    out.push({ track: "algo", text: `${late.length} of your ${late.length + solved.length} solves came after time was up, by about ${mins(median(late.map((s) => s.solved_at - s.time_limit))) || 1} minutes. Say the approach out loud and settle it before you type.` });
  } else if (solved.length >= 3) {
    out.push({ track: "algo", text: `When you solve one in time, it takes about ${mins(median(solved.map((s) => s.solved_at)))} minutes.` });
  }
  return out;
}

// Minutes practiced in each of the last `n` weeks (Monday to Sunday), oldest first.
export function weeks(data, now, n = 8, list = attempts(data)) {
  const monday = new Date(now * 1000);
  monday.setHours(0, 0, 0, 0);
  monday.setDate(monday.getDate() - ((monday.getDay() + 6) % 7));
  const out = Array.from({ length: n }, (_, i) => {
    const from = new Date(monday);
    from.setDate(from.getDate() - 7 * (n - 1 - i));
    const to = new Date(from);
    to.setDate(to.getDate() + 7);
    return { start: from.getTime() / 1000, end: to.getTime() / 1000, minutes: 0, attempts: 0 };
  });
  for (const a of list) {
    const week = out.find((w) => a.at >= w.start && a.at < w.end);
    if (week) { week.minutes += a.seconds / 60; week.attempts += 1; }
  }
  return out.map((w) => ({ ...w, minutes: Math.round(w.minutes) }));
}

// ---------------------------------------------------------------- the plan up to an interview
const pad = (n) => String(n).padStart(2, "0");
export const dayOf = (epoch) => { const d = new Date(epoch * 1000); return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`; };
export const dateOf = (day) => { const [y, m, d] = day.split("-").map(Number); return new Date(y, m - 1, d); };
export const addDays = (day, n) => { const d = dateOf(day); d.setDate(d.getDate() + n); return dayOf(d.getTime() / 1000); };
export const daysBetween = (from, to) => Math.round((dateOf(to) - dateOf(from)) / (DAY * 1000));

const LONGEST = 28; // days planned ahead

/**
 * A day-by-day plan: {over, days: [{day, kind: "practice" | "mock" | "light", minutes, items}]}.
 * plan: {date: "YYYY-MM-DD" of the interview or null, rounds, minutes: per day}. Items are
 * suggestions, plus {done} for what you've attempted today, and {study: true} on reading, which
 * you tick off yourself: data.read is {route: the day you did}. It's worked out from your history
 * up to this morning, so today's list holds still while you work through it.
 */
export function buildPlan(plan, data, now) {
  const today = dayOf(now);
  if (plan.date && plan.date < today) return { over: true, days: [] };
  const morning = dateOf(today).getTime() / 1000;
  const list = attempts(data);
  const before = list.filter((a) => a.at < morning);
  const read = data.read ?? {};
  const doneToday = new Set([
    ...list.filter((a) => a.at >= morning).map((a) => routeOf(a.track, a.id)),
    ...Object.keys(read).filter((route) => read[route] === today),
  ]);
  const count = plan.date ? Math.min(LONGEST, daysBetween(today, plan.date)) : 14;

  // What each round has to offer, in the order to do it.
  const pools = {};
  for (const round of plan.rounds) pools[round] = pool(round, data, morning, before).filter((x) => !(x.study && read[x.route] < today));
  const spent = Object.fromEntries(plan.rounds.map((r) => [r, 0]));
  const take = (round, fits) => {
    const i = pools[round].findIndex(fits);
    if (i < 0) return null;
    const [item] = pools[round].splice(i, 1);
    spent[round] += item.minutes;
    return item;
  };

  const days = [];
  for (let i = 0; i < count; i++) {
    const day = { day: addDays(today, i), kind: "practice", items: [] };
    const left = () => plan.minutes - day.items.reduce((sum, x) => sum + x.minutes, 0);
    if (plan.date && count >= 3 && i === count - 2) {
      // Two days before: every round once, at full length.
      day.kind = "mock";
      for (const round of plan.rounds) {
        const item = take(round, (x) => !x.study && !x.short) ?? take(round, (x) => !x.study);
        if (item) day.items.push(item);
      }
    } else if (plan.date && count >= 2 && i === count - 1) {
      // The day before: something short, then stop.
      day.kind = "light";
      day.items.push({ track: "behavioral", title: "Go through your stories", minutes: 20, route: "#/behavioral", why: "Say each one out loud once.", study: true });
    } else {
      while (left() >= 15) {
        const order = [...plan.rounds].sort((a, b) => spent[a] - spent[b]);
        let item = null;
        for (const round of order) { item = take(round, (x) => x.minutes <= left()); if (item) break; }
        // Nothing fits an empty day (a 90-minute round in a 60-minute day): do the shortest anyway.
        if (!item && !day.items.length) for (const round of order) { item = take(round, () => true); if (item) break; }
        if (!item) break;
        day.items.push(item);
      }
    }
    day.items = day.items.map(({ short, ...x }) => ({ ...x, done: i === 0 && doneToday.has(x.route) }));
    day.minutes = day.items.reduce((sum, x) => sum + x.minutes, 0);
    days.push(day);
  }
  return { over: false, days };
}

// One round's material: reading first if you're new to the round, what's due or weak, then the rest.
function pool(round, data, now, list) {
  const read = (title, route, minutes, why) => ({ track: round, title, route, minutes, why, study: true });
  const isNew = !list.some((a) => a.track === round);
  const out = [];
  if (round === "tech") return data.pages.tech.map((p) => read(p.title, `#/tech/${p.slug}`, 45, p.summary));
  if (isNew && round === "behavioral") out.push(read("How the behavioral round works", "#/behavioral/guide", 20, "The guide: choosing stories and telling them."));
  if (isNew && round === "design") out.push(read("The 45-minute framework", "#/design/framework", 15, "How to pace the round, and what interviewers grade."));
  if (isNew && round === "algo" && data.pages.algo[0]) out.push(read(data.pages.algo[0].title, `#/algo/learn/${data.pages.algo[0].slug}`, 25, data.pages.algo[0].summary));
  const first = suggestions(data, now, { tracks: [round], list });
  const listed = new Set(first.map((x) => x.id));
  const tried = new Set(list.filter((a) => a.track === round).map((a) => a.id));
  const rest = data.items[round].filter((x) => !listed.has(x.id) && !tried.has(x.id))
    .sort((a, b) => (LEVEL[a.difficulty] ?? 0) - (LEVEL[b.difficulty] ?? 0) || a.number - b.number)
    .map((x) => {
      const { item, ...found } = describe(data, round, x.id);
      return { ...found, why: round === "algo" ? item.patterns.join(", ") : round === "behavioral" ? item.theme : "New to you." };
    });
  for (const x of [...first, ...rest]) {
    const item = data.items[round].find((y) => y.id === x.id);
    out.push({ ...x, minutes: x.minutes + (round === "behavioral" ? 5 : REVIEW_MINUTES), short: item.difficulty === "Easy" });
  }
  return out;
}
