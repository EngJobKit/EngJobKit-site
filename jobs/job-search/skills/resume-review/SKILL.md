---
name: resume-review
description: Review the user's current resume against their reference docs and the jobs they want, and write a new, improved resume. A run takes an existing resume, reference docs and job links, reads each posting, finds what the resume is missing or undersells, rewrites it using only facts from those materials, and explains the changes. Use when the user runs /resume-review, or asks to review, improve, rewrite, update or tailor their resume or CV.
---

# Resume review

Takes the user's current resume, their reference docs and the jobs they want, and writes a better resume aimed at those jobs, with a review that explains what changed. The user's original is never edited.

Every line of a resume is a claim the user makes to employers and may be asked about in an interview, so accuracy matters more than polish. Use only facts from the resume, the reference docs or the user's own answers. Never invent or inflate a metric, project, title, date, team size or technology.

## Start of a run

Ask for these three in one message, leaving out any the user already gave, and wait for the answer:

1. **Current resume:** a file (PDF, .docx, Markdown or text) or a Google Doc.
2. **Reference docs:** a folder, files or links, such as a career record, brag doc, behavioral stories and project write-ups.
3. **Job links:** the postings they want. One is enough; three to five show better what these jobs have in common.

The **job-search folder** is `$JOB_SEARCH_DIR` if set, otherwise the current directory if it has `job-paths.json`, `profile.schema.json` or `reference/profile.yaml`, otherwise `~/job-search`. If `job-paths.json` there names a reference folder and a profile, offer that folder and the profile's resume (`resume.google_doc_url`, otherwise `resume.path`) as the defaults, so the user only has to confirm. No profile is needed.

If the user has no reference docs, carry on with the resume and their answers, and tell them the `career-record` skill can write a first one.

## 1. Read everything

- **Resume:** all of it, noting its length, order and layout.
- **Reference docs:** every file in the folder apart from the profile, and the profile's `reference_docs` links if you have Google Drive access. If you have no way to read a file, name it to the user and ask for a PDF or text copy.
- **Job links:** open each one and pull out the company, title, level, required and preferred qualifications, responsibilities, and the terms that come up repeatedly. If a page needs a sign-in or shows a CAPTCHA, ask the user to paste the posting's text. Only read: never click Apply or fill in anything.

## 2. Review the current resume

Read it twice: as a recruiter skimming for half a minute, then as the engineer who would interview the user.

- **Fit:** for each thing the jobs ask for, is it clear on the resume, buried, missing but supported by the reference docs, or not supported by anything?
- **Bullets:** does each say what the user did, how, and what came of it? Note duty lists, vague verbs, missing outcomes and unexplained jargon.
- **Order and space:** is the most relevant material first, and does anything take more room than it earns?
- **Layout:** applicant tracking systems read a single column with standard headings and consistent dates best. Note contact details or text held in images, tables, headers or footers.
- **Language:** typos, tense and consistency.

## 3. Write the new resume

- **Facts only.** Where a number or a detail would make a line much stronger and no source has it, write a placeholder like `[ADD: how much faster?]`.
- Keep employer names, titles, dates and degrees as the current resume has them. If a reference doc disagrees, ask which is right.
- Use the postings' wording for things the user has really done. Never list a skill they don't have, repeat keywords to score higher, or hide text.
- Keep employer-confidential detail out: internal system and project names, unreleased work, and figures that aren't public. Reference docs may be internal; describe the work the way a public resume would.
- Start each bullet with what the user did, then how and the result, in one or two lines.
- Order: name and contact details, a two or three line summary only if it adds something, experience (newest first), selected projects if they help, skills, education.
- Length: one page for up to about eight years of experience, two at most beyond that. Cut the least relevant material first.
- Leave out a photo, age or date of birth, marital status and a full street address.
- Plain, specific language. Avoid "passionate", "results-driven", "leveraged" and "responsible for".
- Write one resume that serves all the links. If the jobs pull in clearly different directions (say, backend engineering and engineering management), say so and ask which to aim at, or offer one version for each.

## 4. Save

Write to a new folder, `resumes/<YYYY-MM-DD>/` in the job-search folder, adding `-2`, `-3` and so on if it exists:

- `<First>_<Last>_Resume.md`: the new resume. Employers see the file name.
- The same resume as a .docx, PDF or Google Doc too, if the tools you already have can make one. If they can't, tell the user how to get a PDF: paste it into a document editor and export it.
- `review.md`:

```markdown
# Resume review
Reviewed <date> against: <job links>

## What the jobs ask for
| Requirement | Old resume | New resume | Source |
|---|---|---|---|

## Changes
| Section | Before | After | Why |
|---|---|---|---|

## Gaps
What the jobs ask for that nothing in the user's materials supports, and what could close each gap.

## Questions for you
- [ADD: ...] and any facts to confirm
```

## 5. Report and finish

Tell the user briefly: the three changes that matter most, the gaps, and your questions. When they answer, update both files and remove the placeholders. The resume isn't finished while any `[ADD]` remains.

If there's a profile, offer to point its `resume.path` at the new PDF or .docx, so the next applications upload it. Change it only if they agree.

## Ground rules

- Never edit or overwrite the user's original resume, or an earlier version in `resumes/`.
- Send the resume to nobody: no resume-checking sites, email or applications. To apply with it, the user runs the `job-apply` skill.
- Keep names, contact details and anything from the reference docs out of web searches and URLs.
