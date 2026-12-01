// The Shortlist page's data: reading what the job-find skill saved, cleaning it with postings.py in
// Pyodide, sorting the postings into lists, and the counts the charts draw.
import assert from "node:assert/strict";
import { test } from "node:test";
import { importSite, readJobsText, tracker } from "./harness.mjs";

const F = await importSite("jobs/shortlist-data.js");

const posting = (o = {}) => ({
  id: "linkedin:1", source: "linkedin", url: "https://jobs.example.com/linkedin/1", title: "Backend Engineer",
  company: "Northwind", location: "Denver, CO", workplace: "hybrid", posted: "2026-11-26", posted_text: "1 day ago",
  salary_text: "", salary_min: null, salary_max: null, easy_apply: null, query: "backend engineer",
  first_seen: "2026-11-27", last_seen: "2026-11-27", also_on: [], ...o,
});
const file = (postings, o = {}) => ({ version: 1, updated_at: "2026-11-27T15:00:00Z", searches: [], postings, ...o });

test("a file that isn't postings.json is refused with a reason", () => {
  assert.throws(() => F.readPostingsFile({ messages: [] }), /no postings list/);
  assert.throws(() => F.readPostingsFile(null), /no postings list/);
  assert.throws(() => F.readPostingsFile(file([], { version: 2 })), /version: 2/);
});

test("postings it can't use are dropped, the rest cleaned", () => {
  const { postings } = F.readPostingsFile(file([
    posting(),
    posting(), // same id again
    posting({ id: "monster:1", source: "monster" }),
    posting({ id: "indeed:2", source: "indeed", title: "" }),
    posting({ id: "indeed:3", source: "indeed", url: "javascript:alert(1)", workplace: "moon", posted: "yesterday",
      salary_min: 190000, salary_max: 150000, company: "", also_on: ["linkedin:1", "monster:9", 7] }),
    "junk",
  ]));
  assert.deepEqual(postings.map((p) => p.id), ["linkedin:1", "indeed:3"]);
  const p = postings[1];
  assert.equal(p.url, "");
  assert.equal(p.workplace, "");
  assert.equal(p.posted, "");
  assert.deepEqual([p.salary_min, p.salary_max], [150000, 190000]);
  assert.equal(p.company, "Company not shown");
  assert.deepEqual(p.also_on, ["linkedin:1"]);
  const one = F.readPostingsFile(file([posting({ salary_min: 120000, salary_max: null })])).postings[0];
  assert.deepEqual([one.salary_min, one.salary_max], [120000, 120000]);
});

test("'posted in the last N days' counts back from the day of the last search", () => {
  const ref = F.refDay(file([]));
  assert.equal(ref, "2026-11-27");
  assert.equal(F.refDay({ updated_at: "" }, "2026-12-01"), "2026-12-01");
  const ps = [posting({ id: "a", posted: "2026-11-27" }), posting({ id: "b", posted: "2026-11-25" }),
    posting({ id: "c", posted: "2026-11-20" }), posting({ id: "d", posted: "" })];
  assert.deepEqual(F.filterPostings(ps, { days: 1, ref }).map((p) => p.id), ["a"]);
  assert.deepEqual(F.filterPostings(ps, { days: 3, ref }).map((p) => p.id), ["a", "b"]);
  assert.deepEqual(F.filterPostings(ps, { days: 0, ref }).map((p) => p.id), ["a", "b", "c", "d"]);
});

test("postings rank by fit, then the posting day, then pay, with what isn't known last", () => {
  const p = (id, fit, posted, salary_min = null, salary_max = salary_min) =>
    posting({ id, fit, posted, salary_min, salary_max });
  const ranked = [
    p("a", "strong", "2026-11-26", 150000, 190000), // middle 170K
    p("b", "strong", "2026-11-26", 165000),
    p("c", "strong", "2026-11-26"),
    p("d", "strong", "2026-11-20", 300000), // older, so pay doesn't lift it
    p("e", "strong", "", 300000),
    p("f", "good", "2026-11-27", 300000), // newer and better paid, but a worse fit
    p("g", "weak", "2026-11-27"),
    p("h", "", "2026-11-27", 300000),
  ];
  assert.deepEqual([...ranked].reverse().sort(F.byRank).map((x) => x.id), ranked.map((x) => x.id));
  const read = F.readPostingsFile(file([posting({ fit: "good" }), posting({ id: "linkedin:2", fit: "constructor" })]));
  assert.deepEqual(read.postings.map((x) => x.fit), ["good", ""]);
});

test("search matches every word across title, company and location", () => {
  const ps = [posting({ id: "a" }), posting({ id: "b", title: "Data Engineer", company: "Contoso", location: "Remote" })];
  assert.deepEqual(F.filterPostings(ps, { q: "engineer denver" }).map((p) => p.id), ["a"]);
  assert.deepEqual(F.filterPostings(ps, { q: "CONTOSO" }).map((p) => p.id), ["b"]);
  assert.deepEqual(F.filterPostings(ps, { source: "indeed" }), []);
  assert.deepEqual(F.filterPostings(ps, { workplace: "hybrid" }).map((p) => p.id), ["a", "b"]);
});

test("postings per day fill the gaps with zeros and stop at the span", () => {
  const rows = F.perDay([posting({ id: "a", posted: "2026-11-24" }), posting({ id: "b", source: "indeed", posted: "2026-11-26" }),
    posting({ id: "c", posted: "2026-11-26" })], "2026-11-27");
  assert.deepEqual(rows, [
    { day: "2026-11-24", linkedin: 1, indeed: 0 }, { day: "2026-11-25", linkedin: 0, indeed: 0 },
    { day: "2026-11-26", linkedin: 1, indeed: 1 }, { day: "2026-11-27", linkedin: 0, indeed: 0 }]);
  const long = F.perDay([posting({ posted: "2026-09-01" })], "2026-11-27", 30);
  assert.equal(long.length, 30);
  assert.equal(long[0].day, "2026-10-29");
  assert.deepEqual(F.perDay([posting({ posted: "" })], "2026-11-27"), []);
});

test("companies group by name the way the tracker does", () => {
  const top = F.topCompanies([posting({ id: "a", company: "Northwind, Inc." }), posting({ id: "b", company: "Northwind" }),
    posting({ id: "c", company: "Contoso" })]);
  assert.deepEqual(top, [{ company: "Northwind, Inc.", count: 2 }, { company: "Contoso", count: 1 }]);
  assert.equal(F.normCompany("The Northwind Company, LLC"), F.normCompany("northwind"));
});

test("pay is binned by the midpoint of each range", () => {
  const bins = F.salaryBins([posting({ id: "a", salary_min: 150000, salary_max: 170000 }),
    posting({ id: "b", salary_min: 205000, salary_max: 215000 }), posting({ id: "c" })]);
  assert.deepEqual(bins, [{ lo: 160000, hi: 180000, count: 1 }, { lo: 180000, hi: 200000, count: 0 }, { lo: 200000, hi: 220000, count: 1 }]);
  assert.deepEqual(F.salaryBins([posting()]), []);
  assert.equal(F.money(152000), "$152K");
});

test("the summary tiles", () => {
  const s = F.summary([posting({ id: "a", posted: "2026-11-27", workplace: "remote", salary_min: 1, salary_max: 2 }),
    posting({ id: "b", workplace: "", company: "Contoso" })], "2026-11-27");
  assert.deepEqual(s, { total: 2, lastDay: 1, companies: 2, withSalary: 1, remote: 1, workplaceStated: 1 });
});

const app = (company, position) => ({ company, position });

test("a posting is applied to when the tracker has that company and role", () => {
  const index = F.applicationIndex([app("Northwind, Inc.", "Sr. Backend Engineer"), app("Contoso", ""), app("", "Backend Engineer")]);
  const at = (company, title) => F.appliedTo(posting({ company, title }), index);
  assert.equal(at("Northwind", "Senior Backend Engineer"), "role");
  assert.equal(at("Northwind", "Data Engineer"), "company");
  assert.equal(at("Contoso", "Backend Engineer"), "company", "the email didn't say which role");
  assert.equal(at("Fabrikam", "Backend Engineer"), "");
  assert.equal(at("Company not shown", "Backend Engineer"), "");
  assert.equal(F.normTitle("Constructor SWE"), "constructor software engineer");
});

test("each posting is in one list: dismissed, else applied, else saved or still to review", () => {
  const index = F.applicationIndex([app("Contoso", "Backend Engineer")]);
  const open = posting(), done = posting({ id: "linkedin:2", company: "Contoso" });
  const list = (p, mark) => F.listOf(p, F.setMark({}, p, mark), index);
  assert.deepEqual(["", "saved", "dismissed"].map((m) => list(open, m)), ["review", "saved", "dismissed"]);
  assert.deepEqual(["", "saved", "dismissed"].map((m) => list(done, m)), ["applied", "applied", "dismissed"]);
  assert.equal(F.listOf(open, { "linkedin:1": "junk" }, index), "review");
  assert.deepEqual(Object.keys(F.LISTS), ["review", "saved", "applied", "dismissed"]);
});

test("a mark holds under every id a posting has, and clearing it clears them all", () => {
  const both = posting({ also_on: ["indeed:ab12"] });
  const marks = F.setMark({ "linkedin:9": "saved" }, both, "dismissed");
  assert.deepEqual(marks, { "linkedin:9": "saved", "linkedin:1": "dismissed", "indeed:ab12": "dismissed" });
  // a later file may list the job under the other site's id
  assert.equal(F.markOf(posting({ id: "indeed:ab12", source: "indeed" }), marks), "dismissed");
  assert.deepEqual(F.setMark(marks, both, ""), { "linkedin:9": "saved" });
});

test("new postings are those no earlier upload had under any id", () => {
  const before = { postings: [posting({ also_on: ["indeed:ab12"] })] };
  const after = { postings: [posting({ id: "indeed:ab12", source: "indeed" }), posting({ id: "linkedin:2" })] };
  assert.deepEqual(F.newIds(before, after), ["linkedin:2"]);
  assert.deepEqual(F.newIds(null, after), [], "everything in a first upload is new, so nothing is tagged");
});

// One search as the skill saves it: the cards' own words.
const search = (o = {}) => ({
  source: "linkedin", query: "backend engineer", location: "Denver, CO", remote: false, days: 1,
  url: "https://jobs.example.com/search", ran_at: "2026-11-27T15:00:00Z", note: "",
  postings: [{ id: "4012", url: "", title: "Senior Backend Engineer", company: "Northwind",
    location: "Denver, CO (Hybrid)", posted_text: "2 days ago", salary_text: "$150K/yr - $190K/yr", easy_apply: null,
    fit: "strong" }],
  ...o,
});

test("a run's file is told apart from other files", () => {
  assert.equal(F.searchesIn([search(), search({ source: "Indeed" })]).length, 2);
  assert.equal(F.searchesIn(search()).length, 1);
  for (const other of [file([posting()]), [], [search(), {}], { messages: [] }, [search({ source: "monster" })], null]) {
    assert.equal(F.searchesIn(other), null, JSON.stringify(other));
  }
});

test("uploaded searches are cleaned and add up without duplicates", async () => {
  const call = await tracker();
  const first = call("add_postings", { data: null, searches: [search()] });
  assert.equal(first.counts.new, 1);
  const a = F.readPostingsFile(first.data);
  assert.deepEqual(
    [a.postings[0].posted, a.postings[0].workplace, a.postings[0].salary_min, a.postings[0].url],
    ["2026-11-25", "hybrid", 150000, "https://www.linkedin.com/jobs/view/4012/"]);

  // the next day's run: the same job again, and its copy on the other site, on top of what the page kept
  const next = [search({ ran_at: "2026-11-28T15:00:00Z" }), search({ source: "indeed", ran_at: "2026-11-28T15:01:00Z",
    postings: [{ id: "ab12", title: "Sr. Backend Engineer", company: "Northwind, Inc.", location: "Hybrid work in Denver, CO",
      easy_apply: true }] })];
  const second = call("add_postings", { data: F.forMerge(a), searches: next });
  assert.deepEqual([second.counts.new, second.counts.seen, second.counts.also_on], [0, 1, 1]);
  const b = F.readPostingsFile(second.data);
  assert.equal(b.postings.length, 1);
  assert.deepEqual(b.postings[0].also_on, ["indeed:ab12"]);
  assert.equal(b.postings[0].easy_apply, true);
  assert.equal(b.postings[0].fit, "strong", "the grade survives the round trip through the page");
  assert.deepEqual([b.postings[0].first_seen, b.postings[0].last_seen], ["2026-11-27", "2026-11-28"]);
  assert.equal(b.updated_at, "2026-11-28T15:01:00Z");
  assert.equal(b.searches.length, 3);

  // an older file uploaded late, and again: nothing is counted twice, and the latest search stays latest
  const again = call("add_postings", { data: F.forMerge(b), searches: [search()] });
  assert.deepEqual([again.data.postings.length, again.data.searches.length], [1, 3]);
  assert.equal(again.data.updated_at, "2026-11-28T15:01:00Z");
});

test("a company the cards didn't show is filled in by a later search", async () => {
  const call = await tracker();
  const card = { id: "1", title: "Engineer", company: "" };
  const a = F.readPostingsFile(call("add_postings", { data: null, searches: [search({ postings: [card] })] }).data);
  assert.equal(a.postings[0].company, "Company not shown");
  const b = call("add_postings", { data: F.forMerge(a), searches: [search({ postings: [{ ...card, company: "Contoso" }] })] });
  assert.equal(b.data.postings[0].company, "Contoso");
});

test("a search that can't be read is reported in a sentence", async () => {
  const call = await tracker();
  assert.match(call("add_postings", { data: null, searches: [search({ ran_at: "yesterday" })] }).error, /yesterday/);
});

test("the sample the page offers is a postings.json the page reads whole", async () => {
  const raw = JSON.parse(await readJobsText("sample-postings.json"));
  const { postings, searches } = F.readPostingsFile(raw);
  assert.equal(postings.length, raw.postings.length, "every sample posting survives the checks");
  assert.ok(searches.length > 0);
  assert.ok(postings.every((p) => p.url.startsWith("https://") && new URL(p.url).hostname.endsWith("example.com")),
    "sample links go to example.com, never to real postings");
  assert.ok(new Set(postings.map((p) => p.source)).size === 2);
  assert.ok(postings.some((p) => p.salary_min) && postings.some((p) => p.also_on.length));
});
