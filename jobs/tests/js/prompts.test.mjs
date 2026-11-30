// The prompts the AI skills page builds for your agent.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { test } from "node:test";
import { REPO, importSite, readJobsText } from "./harness.mjs";

const { SKILLS, skill } = await importSite("jobs/prompts.js");

test("every skill has what the page shows", () => {
  assert.deepEqual(SKILLS.map((s) => s.id), ["career-record", "job-find", "job-apply", "job-contacts", "interview-prep"]);
  // these run with nothing typed in (the skill asks, or uses your profile); the others need input
  const bare = ["career-record", "job-find", "job-apply"];
  for (const s of SKILLS) {
    assert.ok(s.title && s.does && Array.isArray(s.fields), s.id);
    assert.equal(s.prompt({}), bare.includes(s.id) ? `/${s.id}` : "", `${s.id} with nothing filled in`);
  }
});

test("the skills that drive a browser are marked as using Chrome", () => {
  assert.deepEqual(SKILLS.filter((s) => s.browser).map((s) => s.id), ["job-find", "job-apply", "job-contacts"]);
});

test("job-apply: one link per line, and a batch command for several", () => {
  const s = skill("job-apply");
  assert.equal(s.prompt({ links: " \n " }), "/job-apply", "no links: the skill asks for them");
  assert.equal(s.prompt({ links: " https://a.example/1 \n\n" }), "/job-apply https://a.example/1");
  assert.equal(s.batch({ links: "https://a.example/1" }), "");
  const v = { links: "https://a.example/1\r\nhttps://b.example/2" };
  assert.equal(s.prompt(v), "/job-apply https://a.example/1\nhttps://b.example/2");
  assert.equal(s.batch(v), "python skills/job-apply/scripts/apply.py run https://a.example/1 https://b.example/2");
});

test("the career-record skill is a download of its own, the same file the kit holds", async () => {
  const s = skill("career-record");
  const kit = await readFile(join(REPO, "jobs", "job-search", "skills", s.id, "SKILL.md"), "utf8");
  assert.equal(await readJobsText(s.download), kit);
});

test("job-contacts needs the company", () => {
  const s = skill("job-contacts");
  assert.equal(s.prompt({ role: "SRE" }), "");
  assert.equal(s.prompt({ company: "Northwind", role: "SRE", team: "Payments" }),
    "/job-contacts Find people to contact at Northwind about the SRE role.\nTeam: Payments");
});

test("interview-prep adds the tracker's status and the email context", () => {
  const s = skill("interview-prep");
  assert.equal(s.prompt({ company: "Northwind" }), "/interview-prep Northwind\n\nRole: not stated");
  const text = s.prompt({ company: "Northwind", role: "Backend Engineer", status: "interviewing",
    lastDate: "Oct 24, 2026", context: "## Applications at Northwind (1)" });
  assert.match(text, /^\/interview-prep Northwind\n\nRole: Backend Engineer\nStatus: interviewing \(latest email Oct 24, 2026\)\n/);
  assert.match(text, /Keep names, email text, links and ids out of any web search\./);
  assert.ok(text.endsWith("## Applications at Northwind (1)"));
});

test("job-find: only what differs from the defaults goes in the prompt", () => {
  const s = skill("job-find");
  assert.equal(s.prompt({ days: "1", sources: "both", locations: "\n \n" }), "/job-find");
  assert.equal(s.prompt({ keywords: " platform engineer ", locations: "Denver, CO\r\nRemote", days: "7", sources: "indeed" }),
    "/job-find\nKeywords: platform engineer\nLocations: Denver, CO; Remote\nPosted within: 7 days\nSites: Indeed only");
  assert.ok(s.fields.filter((f) => f.kind === "select").every((f) => f.options[0][0] && f.options.length > 1));
});
