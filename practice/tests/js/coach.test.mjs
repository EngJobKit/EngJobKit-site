// coach.js: what to practice next, what's due, strengths by pattern, and the plan up to an
// interview, over a small made-up history. And stories.js, which reads a story file.
import assert from "node:assert/strict";
import { describe, test } from "node:test";

import { data as content, importSite } from "./harness.mjs";

const coach = await importSite("coach.js");
const { storiesFromMarkdown } = await importSite("stories.js");

const DAY = 86400;
const NOW = new Date(2027, 0, 13, 15, 0).getTime() / 1000; // a Wednesday afternoon

const problem = (id, number, difficulty, patterns) => ({ id, number, title: id, difficulty, patterns, minutes: { Easy: 20, Medium: 30, Hard: 40 }[difficulty] });
function world({ algo = [], coding = [], design = [], behavioral = [], read } = {}) {
  return {
    items: {
      algo: [problem("sum", 1, "Easy", ["Hashing"]), problem("group", 2, "Medium", ["Hashing"]), problem("stairs", 3, "Easy", ["DP"]), problem("coins", 4, "Medium", ["DP"]), problem("graph", 5, "Medium", ["BFS"])],
      coding: [{ id: "store", number: 1, title: "Store" }, { id: "bank", number: 2, title: "Bank" }],
      design: [{ id: "paste", number: 1, title: "Paste" }, { id: "chat", number: 2, title: "Chat" }],
      behavioral: [{ id: "conflict", number: 1, title: "Conflict", theme: "Conflict" }, { id: "outage", number: 2, title: "Outage", theme: "Failure" }],
    },
    patterns: ["BFS", "DP", "Hashing"],
    pages: { algo: [{ slug: "approach", title: "Approach", summary: "How." }], design: [], tech: [{ slug: "demo", title: "Demo", summary: "Code." }] },
    sessions: { algo, coding, design, behavioral },
    read,
  };
}
const solve = (id, daysAgo, how = "solved") => ({
  problem_id: id, status: "finished", started_at: NOW - daysAgo * DAY, elapsed: 900, time_limit: 1800, solved_at: how === "failed" ? null : 800,
  timed: { solved: how === "solved" }, final: { solved: how !== "failed", best: { passed: 5, total: 10 } },
});

describe("what's due for another try", () => {
  const dueIn = (tries) => Math.round(-coach.schedule(world({ algo: tries }), NOW)[0].overdue);

  test("solved in time: 7 days, then 21, 60 and 120", () => {
    assert.equal(dueIn([solve("sum", 0)]), 7);
    assert.equal(dueIn([solve("sum", 9), solve("sum", 0)]), 21);
    assert.equal(dueIn([solve("sum", 90), solve("sum", 60), solve("sum", 0)]), 60);
    assert.equal(dueIn([5, 4, 3, 2, 1, 0].map((n) => solve("sum", n * 100))), 120);
  });

  test("a miss brings it back within days and starts the count again", () => {
    assert.equal(dueIn([solve("sum", 0, "failed")]), 1);
    assert.equal(dueIn([solve("sum", 0, "late")]), 3);
    assert.equal(dueIn([solve("sum", 40), solve("sum", 20), solve("sum", 5, "failed"), solve("sum", 0)]), 7);
  });

  test("running, abandoned and unknown problems don't count", () => {
    const running = { ...solve("sum", 0), status: "active" };
    const abandoned = { ...solve("sum", 0, "failed"), elapsed: 30 };
    assert.deepEqual(coach.schedule(world({ algo: [running, abandoned, solve("gone", 3)] }), NOW), []);
  });
});

describe("strengths by pattern", () => {
  const name = (tries, pattern = "DP") => coach.strengthName(coach.strengths(world({ algo: tries }), NOW).find((p) => p.pattern === pattern).score);

  test("one solve is a start, two are strong, one failure needs work", () => {
    assert.equal(name([]), "New");
    assert.equal(name([solve("stairs", 0)]), "Getting there");
    assert.equal(name([solve("stairs", 1), solve("coins", 0)]), "Strong");
    assert.equal(name([solve("stairs", 0, "failed")]), "Needs work");
    assert.equal(name([solve("stairs", 0)], "Hashing"), "New");
  });

  test("old attempts count for less", () => {
    assert.equal(name([solve("stairs", 200, "failed"), solve("stairs", 1), solve("coins", 0)]), "Strong");
    assert.equal(name([solve("stairs", 200), solve("coins", 200), solve("coins", 0, "failed")]), "Needs work");
  });
});

describe("what to do next", () => {
  test("with no history: a short problem first, and one of each kind of round", () => {
    const found = coach.suggestions(world(), NOW);
    assert.equal(found[0].id, "sum");
    assert.match(found[0].why, /20-minute start/);
    assert.deepEqual(new Set(found.slice(0, 4).map((x) => x.track)), new Set(["algo", "coding", "design", "behavioral"]));
    for (const x of found) assert.ok(x.title && x.route && x.minutes && x.why);
  });

  test("something due comes first, and a miss before a solve", () => {
    const found = coach.suggestions(world({ algo: [solve("sum", 8), solve("coins", 8, "failed")] }), NOW, { tracks: ["algo"] });
    assert.deepEqual(found.slice(0, 2).map((x) => x.id), ["coins", "sum"]);
    assert.match(found[0].why, /You didn't solve it 8 days ago/);
    assert.match(found[1].why, /You solved it 8 days ago/);
  });

  test("a pattern is called weak only after a miss", () => {
    const why = (how) => coach.suggestions(world({ algo: [solve("stairs", 0, how)] }), NOW, { tracks: ["algo"] }).find((x) => x.id === "coins")?.why;
    assert.match(why("failed"), /weaker patterns/);
    assert.match(why("solved"), /make it stick/);
  });
});

describe("the plan up to an interview", () => {
  const plan = { date: "2027-01-23", rounds: ["algo", "design", "behavioral"], minutes: 60 };

  test("fills each day up to the interview, with a full run two days before and a light last day", () => {
    const { over, days } = coach.buildPlan(plan, world(), NOW);
    assert.equal(over, false);
    assert.equal(days.length, 10);
    assert.equal(days[0].day, "2027-01-13");
    assert.deepEqual(days.slice(-2).map((d) => d.kind), ["mock", "light"]);
    assert.equal(days.at(-1).day, "2027-01-22");
    const practice = days.flatMap((d) => d.items).filter((x) => !x.study).map((x) => x.route);
    assert.equal(new Set(practice).size, practice.length, "nothing twice");
    assert.ok(days[0].items.some((x) => x.route === "#/algo/learn/approach"), "reading first when a round is new");
  });

  test("days keep to the time you have, unless one round alone is longer", () => {
    for (const d of coach.buildPlan(plan, world(), NOW).days.filter((x) => x.kind === "practice")) {
      assert.ok(d.minutes <= 60 || d.items.length === 1, `${d.day}: ${d.minutes} min`);
    }
    const [first] = coach.buildPlan({ ...plan, rounds: ["coding"], minutes: 45 }, world(), NOW).days;
    assert.deepEqual(first.items.map((x) => x.id), ["store"]);
  });

  test("today's list holds still as you work through it, and ticks what you've done", () => {
    const before = coach.buildPlan(plan, world(), NOW).days;
    const all = before.flatMap((d) => d.items);
    const next = all.find((x) => x.track === "algo" && !x.study);
    const after = coach.buildPlan(plan, world({ algo: [solve(next.id, 0)], read: { "#/algo/learn/approach": "2027-01-13" } }), NOW).days[0].items;
    assert.deepEqual(after.map((x) => x.route), before[0].items.map((x) => x.route));
    assert.equal(after.find((x) => x.route === "#/algo/learn/approach").done, true);
    // Read yesterday: it's gone from the plan.
    const later = coach.buildPlan(plan, world({ read: { "#/algo/learn/approach": "2027-01-12" } }), NOW).days;
    assert.ok(!later.flatMap((d) => d.items).some((x) => x.route === "#/algo/learn/approach"));
  });

  test("a past date is over, and no date plans two weeks", () => {
    assert.equal(coach.buildPlan({ ...plan, date: "2027-01-12" }, world(), NOW).over, true);
    assert.equal(coach.buildPlan({ ...plan, date: null }, world(), NOW).days.length, 14);
  });

  test("days are counted by the calendar, across a clock change", () => {
    assert.equal(coach.daysBetween("2027-03-01", "2027-04-01"), 31);
    assert.equal(coach.addDays("2027-10-30", 5), "2027-11-04");
  });
});

test("weeks run Monday to Sunday and add up the minutes", () => {
  const got = coach.weeks(world({ algo: [solve("sum", 0), solve("coins", 2), solve("group", 3)] }), NOW, 2);
  assert.deepEqual(got.map((w) => [w.attempts, w.minutes]), [[1, 15], [2, 30]]);
  assert.equal(new Date(got[1].start * 1000).getDay(), 1);
});

describe("stories read from a file", () => {
  const themes = content.behavioral.themes;

  test("one per heading, with its theme and parts, as the career-record skill writes them", () => {
    const [a, b] = storiesFromMarkdown(`# Behavioral stories

## A disagreement: the ledger cutover date

**Situation.** Two teams, two dates.
More on that.

**What I did.** Wrote down both risks.

**Result:** We moved it a week.

**What I learned.** Ask earlier.

## Something I'm proud of

Halved the page load.
`, themes);
    assert.equal(a.title, "The ledger cutover date");
    assert.deepEqual(a.themes, ["Conflict"]);
    assert.equal(a.situation, "Two teams, two dates.\nMore on that.");
    assert.equal(a.action, "Wrote down both risks.");
    assert.equal(a.result, "We moved it a week.\n\nWhat I learned: Ask earlier.");
    assert.equal(b.title, "Something I'm proud of");
    assert.deepEqual(b.themes, ["Impact"]);
    assert.equal(b.situation, "Halved the page load.");
  });

  test("a file without stories gives none", () => {
    assert.deepEqual(storiesFromMarkdown("Just text.\n\n## Empty heading\n", themes), []);
  });
});
