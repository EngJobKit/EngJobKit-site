// The text the AI skills page copies into your agent.
import assert from "node:assert/strict";
import { test } from "node:test";
import { importSite, readJobsText } from "./harness.mjs";

const { SECTIONS, SKILLS, compose, skill } = await importSite("jobs/prompts.js");
const instructions = JSON.parse(await readJobsText("skills.json"));

test("every skill has what the page shows, and instructions to copy", () => {
  const ids = ["career-record", "resume-review", "job-find", "job-apply", "job-contacts", "interview-prep"];
  assert.deepEqual(SKILLS.map((s) => s.id), ids);
  assert.deepEqual(Object.keys(instructions), ids);
  // these can be copied with nothing typed in (the skill asks, or uses your profile); the others need input
  const bare = ["career-record", "resume-review", "job-find", "job-apply"];
  for (const s of SKILLS) {
    assert.ok(s.title && s.does && Array.isArray(s.fields), s.id);
    const text = compose(s, {}, instructions[s.id]);
    if (!bare.includes(s.id)) {
      assert.ok(s.missing({}), s.id);
      assert.equal(text, "", `${s.id} with nothing filled in`);
      continue;
    }
    assert.ok(text.endsWith(instructions[s.id]), `${s.id}: the whole skill is in the copied text`);
    assert.doesNotMatch(text, /My request:/);
  }
});

test("the copied text is the request, then the whole skill", () => {
  const s = skill("job-contacts");
  const text = compose(s, { company: "Northwind" }, "# Job contacts\n\nDo it.");
  assert.match(text, /^Follow the instructions below\./);
  assert.match(text, /Don't download or install any software or scripts/);
  assert.ok(text.endsWith(
    "\n\nMy request:\nFind people to contact at Northwind.\n\n===== Instructions: job-contacts =====\n\n# Job contacts\n\nDo it."));
  assert.equal(compose(s, { company: "Northwind" }, undefined), "", "nothing to copy until the instructions load");
});

test("the skills are in three sections, in the order a search goes", () => {
  assert.deepEqual(SECTIONS, ["Search-prep", "Search", "Interview-prep"]);
  const inSection = (name) => SKILLS.filter((s) => s.section === name).map((s) => s.id);
  assert.deepEqual(SECTIONS.map(inSection),
    [["career-record", "resume-review"], ["job-find", "job-apply", "job-contacts"], ["interview-prep"]]);
});

test("the skills that drive a browser are marked as using Chrome", () => {
  assert.deepEqual(SKILLS.filter((s) => s.browser).map((s) => s.id), ["job-find", "job-apply", "job-contacts"]);
});

test("a skill that needs a third-party account names it", () => {
  const accounts = Object.fromEntries(SKILLS.filter((s) => s.accounts).map((s) => [s.id, s.accounts]));
  assert.deepEqual(accounts, { "job-find": ["LinkedIn", "Indeed"], "job-contacts": ["LinkedIn"] });
});

test("job-find is the skill whose results you upload, on the Shortlist page", () => {
  assert.deepEqual(SKILLS.filter((s) => s.upload).map((s) => [s.id, s.upload]), [["job-find", "#/shortlist"]]);
  assert.match(instructions["job-find"], /\/jobs\/#\/shortlist/);
});

test("resume-review: only what you typed goes in the request", () => {
  const s = skill("resume-review");
  assert.equal(s.request({ resume: " ", links: "\n" }), "");
  assert.equal(s.request({ resume: " resume.pdf ", docs: "~/reference", links: "https://a.example/1\r\n\nhttps://b.example/2" }),
    "Current resume: resume.pdf\nReference docs: ~/reference\nJob links:\nhttps://a.example/1\nhttps://b.example/2");
});

test("job-apply: one link per line", () => {
  const s = skill("job-apply");
  assert.equal(s.request({ links: " \n " }), "", "no links: the skill asks for them");
  assert.equal(s.request({ links: " https://a.example/1 \r\n\nhttps://b.example/2" }),
    "Job links:\nhttps://a.example/1\nhttps://b.example/2");
});

test("job-contacts needs the company", () => {
  const s = skill("job-contacts");
  assert.equal(s.missing({ role: "SRE" }), "Add the company.");
  assert.equal(s.missing({ company: "Northwind" }), "");
  assert.equal(s.request({ company: "Northwind", role: "SRE", team: "Payments" }),
    "Find people to contact at Northwind about the SRE role.\nTeam: Payments");
});

test("interview-prep adds the tracker's status and the email context", () => {
  const s = skill("interview-prep");
  assert.equal(s.request({ company: "Northwind" }), "Company: Northwind\nRole: not stated");
  const text = s.request({ company: "Northwind", role: "Backend Engineer", status: "interviewing",
    lastDate: "Oct 24, 2026", context: "## Applications at Northwind (1)" });
  assert.match(text, /^Company: Northwind\nRole: Backend Engineer\nStatus: interviewing \(latest email Oct 24, 2026\)\n/);
  assert.match(text, /Keep names, email text, links and ids out of any web search\./);
  assert.ok(text.endsWith("## Applications at Northwind (1)"));
});

test("job-find: only what differs from the defaults goes in the request", () => {
  const s = skill("job-find");
  assert.equal(s.request({ days: "1", sources: "both", locations: "\n \n" }), "");
  assert.equal(s.request({ keywords: " platform engineer ", locations: "Denver, CO\r\nRemote", days: "7", sources: "indeed" }),
    "Keywords: platform engineer\nLocations: Denver, CO; Remote\nPosted within: 7 days\nSites: Indeed only");
  assert.ok(s.fields.filter((f) => f.kind === "select").every((f) => f.options[0][0] && f.options.length > 1));
});

test("job-find: the max is optional, 15 when left empty", () => {
  const s = skill("job-find");
  for (const max of [undefined, "", " ", "15"]) {
    assert.equal(s.missing({ max }), "");
    assert.equal(s.request({ max }), "", "the default isn't repeated in the request");
  }
  assert.equal(s.request({ max: " 40 " }), "Max postings: 40");
  for (const max of ["0", "-3", "2.5", "ten"]) {
    assert.ok(s.missing({ max }), max);
    assert.equal(compose(s, { max }, "Do it."), "", `nothing to copy with a max of ${max}`);
  }
  assert.match(instructions["job-find"], /\*\*Max postings:\*\* optional\..*15 unless the user gives another number/);
});
