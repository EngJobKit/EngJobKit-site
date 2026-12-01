// The skills on the AI skills page: what each does, the details you type in, and the text its
// Copy skill button copies: your request, then the skill's instructions (skills.json, which
// jobs/build.py puts together from jobs/job-search/). No page code here, so the Node tests can
// check the text. section: the heading it sits under. browser: it drives your Chrome. accounts:
// the third-party accounts it needs, each shown as a badge on its card.

const lines = (text) => String(text || "").split(/\r?\n/).map((s) => s.trim()).filter(Boolean);

export const SECTIONS = ["Search-prep", "Search", "Interview-prep"];

export const SKILLS = [
  {
    id: "career-record",
    section: "Search-prep",
    title: "Record your career",
    does: "Writes a reference folder with your career record, project write-ups, a brag doc and behavioral stories, leaving confidential detail out. Then offers to set up your application profile. Made to run on your work computer.",
    after: "On your work computer, open this page and copy the skill there. Check that your employer allows your AI agent on work material, and read what it wrote before it leaves that computer.",
    fields: [],
    request: () => "",
  },
  {
    id: "resume-review",
    section: "Search-prep",
    title: "Review your resume",
    does: "Reads your resume, your reference docs and the jobs you want, then writes a new, improved resume with notes on what changed. Your original isn't edited.",
    fields: [
      { id: "resume", label: "Current resume: file or link (optional: it asks)", kind: "text", placeholder: "~/job-search/reference/resume.pdf" },
      { id: "docs", label: "Reference docs: folder or links (optional: it asks)", kind: "text", placeholder: "~/job-search/reference" },
      { id: "links", label: "Job links, one per line (optional: it asks)", kind: "textarea", placeholder: "https://job-boards.greenhouse.io/…\nhttps://jobs.lever.co/…" },
    ],
    request: (v) => {
      const out = [];
      if (v.resume?.trim()) out.push(`Current resume: ${v.resume.trim()}`);
      if (v.docs?.trim()) out.push(`Reference docs: ${v.docs.trim()}`);
      const links = lines(v.links);
      if (links.length) out.push("Job links:", ...links);
      return out.join("\n");
    },
  },
  {
    id: "job-find",
    section: "Search",
    title: "Find open positions",
    does: "Searches LinkedIn and Indeed in Chrome for recent postings that fit your profile, ranks them by fit to your resume, then newest, then pay, and saves the top ones to a file. Read-only: it never applies or messages anyone.",
    upload: "#/shortlist", // where the file it saves goes: a link next to Copy skill
    after: "When it finishes, upload the file it saved, then pick the postings to apply to.",
    browser: true,
    accounts: ["LinkedIn", "Indeed"],
    fields: [
      { id: "keywords", label: "Keywords (optional)", kind: "text", placeholder: "Default: your target roles" },
      { id: "locations", label: "Locations, one per line (optional)", kind: "textarea", placeholder: "Default: where you'd work\nDenver, CO\nRemote" },
      { id: "days", label: "Posted within", kind: "select", options: [["1", "The last day"], ["3", "3 days"], ["7", "A week"], ["14", "2 weeks"]] },
      { id: "sources", label: "Sites", kind: "select", options: [["both", "LinkedIn and Indeed"], ["linkedin", "LinkedIn only"], ["indeed", "Indeed only"]] },
      { id: "max", label: "Max postings (optional)", kind: "number", placeholder: "Default: 15" },
    ],
    missing: (v) => (/^\s*(0*[1-9]\d*)?\s*$/.test(v.max ?? "") ? "" : "Max postings must be a whole number, 1 or more."),
    // Everything is optional: the skill falls back to the profile's roles and locations, the last day, both sites,
    // 15 postings.
    request: (v) => {
      const extra = [];
      if (v.keywords?.trim()) extra.push(`Keywords: ${v.keywords.trim()}`);
      const locs = lines(v.locations);
      if (locs.length) extra.push(`Locations: ${locs.join("; ")}`);
      if (v.days && v.days !== "1") extra.push(`Posted within: ${v.days} days`);
      if (v.sources === "linkedin" || v.sources === "indeed") extra.push(`Sites: ${v.sources === "linkedin" ? "LinkedIn" : "Indeed"} only`);
      const max = Number(v.max);
      if (max && max !== 15) extra.push(`Max postings: ${max}`);
      return extra.join("\n");
    },
  },
  {
    id: "job-apply",
    section: "Search",
    title: "Fill in applications",
    does: "Asks for your reference folder, your profile (none yet? it asks you the questions and writes it) and job links. Then it fills each application in Chrome and drafts the written answers. Stops before Submit.",
    browser: true,
    fields: [
      { id: "links", label: "Job links, one per line (optional: it asks)", kind: "textarea", placeholder: "https://job-boards.greenhouse.io/…\nhttps://jobs.lever.co/…" },
    ],
    request: (v) => {
      const links = lines(v.links);
      return links.length ? ["Job links:", ...links].join("\n") : "";
    },
  },
  {
    id: "job-contacts",
    section: "Search",
    title: "Find people to contact",
    does: "Finds a recruiter, an engineer and the likely hiring manager on LinkedIn, and drafts a note to each. Sends nothing.",
    browser: true,
    accounts: ["LinkedIn"],
    fields: [
      { id: "company", label: "Company", kind: "text", placeholder: "Northwind" },
      { id: "role", label: "Role", kind: "text", placeholder: "Senior Backend Engineer" },
      { id: "team", label: "Team or tech area (optional)", kind: "text", placeholder: "Payments platform" },
      { id: "link", label: "Posting link (optional)", kind: "text", placeholder: "https://…" },
    ],
    // missing: why the skill can't be copied yet
    missing: (v) => (v.company?.trim() ? "" : "Add the company."),
    request: (v) => {
      const about = v.role?.trim() ? ` about the ${v.role.trim()} role` : "";
      return [`Find people to contact at ${v.company?.trim()}${about}.`,
        v.team?.trim() ? `Team: ${v.team.trim()}` : "", v.link?.trim() ? `Posting: ${v.link.trim()}` : ""]
        .filter(Boolean).join("\n");
    },
  },
  {
    id: "interview-prep",
    section: "Interview-prep",
    title: "Research the interview loop",
    does: "Researches the company's interview loop, culture and recent news, and writes a study guide that answers “Why this company?” from your background and maps likely questions to your stories.",
    fields: [
      { id: "app", label: "Application from your tracker (optional)", kind: "app" },
      { id: "company", label: "Company", kind: "text", placeholder: "Northwind" },
      { id: "role", label: "Role", kind: "text", placeholder: "Senior Backend Engineer" },
    ],
    missing: (v) => (v.company?.trim() ? "" : "Pick an application or add the company."),
    request: (v) => {
      const head = [`Company: ${v.company?.trim()}`, `Role: ${v.role?.trim() || "not stated"}`];
      if (v.status) head.push(`Status: ${v.status}${v.lastDate ? ` (latest email ${v.lastDate})` : ""}`);
      if (v.context) {
        head.push("", "What my email says about this application is below, for context. Keep names, email text, "
          + "links and ids out of any web search.", "", v.context);
      }
      return head.join("\n");
    },
  },
];

export const skill = (id) => SKILLS.find((s) => s.id === id);

// The text to paste into an agent, or "" while a required detail is missing (or there are no
// instructions to send).
export function compose(s, values, instructions) {
  if (!instructions || s.missing?.(values)) return "";
  const request = s.request(values);
  return [
    "Follow the instructions below. Everything they need is in this message: where they name another file or "
      + "skill, it is included further down under that name. Don't download or install any software or scripts for this.",
    request ? `My request:\n${request}` : "",
    `===== Instructions: ${s.id} =====`,
    instructions,
  ].filter(Boolean).join("\n\n");
}
