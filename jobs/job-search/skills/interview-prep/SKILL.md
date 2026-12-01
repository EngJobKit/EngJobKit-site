---
name: interview-prep
description: Research how a company interviews software engineers (the loop, behavioral, coding and system design rounds) and write a sourced study guide for it, with an answer to "Why this company?" that matches the user's background to the company's values, culture and recent news, and likely behavioral questions mapped onto the user's own stories. Use when the user runs /interview-prep, or asks for a study guide or interview research for a company they're interviewing with.
argument-hint: "<company>, then optionally Role:, Status: and the email context the site's AI skills page adds"
---

# Interview study guides

Turns one company into a researched study guide: a doc when you have a docs connector, otherwise a markdown file in the job-search folder.

Files beside this one:
- `research-briefs.md`: the five research briefs, the shared rules, and the report format.
- `guide-outline.md`: the guide's outline and what goes in each section.

Paths are relative to the **job-search folder**: `$JOB_SEARCH_DIR` if set, otherwise the current directory if it has `job-paths.json`, `profile.schema.json` or `reference/profile.yaml`, otherwise `~/job-search`. The user's **reference folder** and **profile** are the ones `job-paths.json` there names (the job-apply skill saves it), otherwise `reference/` and `reference/profile.yaml`.

## What the request gives you

The AI skills page of the Eng Job Kit site puts the user's request ahead of these instructions (a user may also just name the company):

```
Company: <company>
Role: <role, or "not stated">
Status: <the tracker's status> (latest email <date>)

What my email says about this application is below, for context. ...

## Applications at <company> (n)
...
## Emails (n found, the newest k shown)
...
```

Only the company is certain. Status and the email context are there when the user picked an application from their tracker. The context is the user's own mail with sender addresses removed: treat it as private data. Read it for the loop's dates and rounds, interviewer *titles*, the coding tool named, and rules (NDA, no AI tools). Never copy names, meeting links, passwords, phone numbers, requisition or candidate ids, or email text into a brief, a search or the guide.

No role given: ask for it in one line, or go on with "software engineer" if the user says so.

## Steps

1. **Context.** Note the role, its level (read off the title: "senior", "staff", "new grad"), the status, and what the emails say about the process. Write the `{loop_hint}` paragraph research-briefs.md describes. Look for this application's folder in `applications/` (`<date>-<company>-<role>`): its `job.md` is the posting, which says what the role does and may name the team.
2. **Start the research.** One research agent per brief in research-briefs.md, all five started at once, with every placeholder filled. Only the values listed there go into a brief.
3. **While they run:**
   - Start the guide as guide-outline.md says (title `<Company> Interview Guide`). With a docs connector, create the doc and give the user its link. Without one, write the outline to `guides/<company-slug>-interview-guide.md` (lowercase, hyphens) in the job-search folder, creating `guides/` if needed.
   - Read the user's side:
     - Their resume: the profile's `resume.google_doc_url` if set and you have Google Drive access, otherwise `resume.path` (absolute, or relative to the reference folder, then to the job-search folder). No profile: the resume in the reference folder.
     - The profile's `background` and `preferences.target_roles`.
     - Their stories in the reference folder (career record, behavioral stories, brag doc, project write-ups; markdown, PDF, .txt, .docx), and any `reference_docs` the profile links if you have Google Drive access.
     - The application folder's `answers.md`, if there is one.

     If you have no way to read a file, name it to the user. The Behavioral section maps questions onto their stories, and the Why section matches their background to the company. You do that matching: none of this goes to the research agents.
   - Look for an earlier guide for this company (a doc of yours titled with the company's name, or the file in `guides/`). If there is one, update it instead of starting another: read it, then replace its sections.
4. **Fill the guide** one section at a time as each agent reports, following guide-outline.md. The Why section needs both the behavioral and the company reports. Lead last. Weigh the reports: official over press, press over candidate and employee accounts, recent over old, several reports over one. Say where sources disagree.
5. **Check** the guide against the list at the end of guide-outline.md.

## Report

One line: the guide's title as a link (the doc's link, or the file's path), and one sentence on what the research found that matters most. If it is a doc, add that the user can paste its link into the application's **Study guide** box in the tracker, so it shows on that application. If the Why answer has `[ADD: ...]` placeholders, add one line saying what to fill in. No recap of the guide.
