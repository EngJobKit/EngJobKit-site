---
name: career-record
description: Create a reference folder of documents about the user's career (a record of major projects, timeline and awards, project write-ups, a brag doc and behavioral stories) with confidential information left out, meant to be run on a company computer. Use when the user runs /career-record, or asks to record their projects, work history or awards, or to write a brag doc, behavioral stories or project write-ups, for later use in resumes, applications and interviews.
---

# Career record

Write the user's reference documents in a `reference/` folder: what they've done, worded so that it's safe for someone outside the company to read. This usually runs on a work computer, so keeping confidential information out matters more than detail. The last step offers to set up their application profile.

First, tell the user: use this only if their employer allows this AI tool for work material, and check company policy before copying the files off this computer.

## Rules

These cover every document, file names included.

- Send nothing anywhere: no web searches, uploads, email, messages or connectors. The only files you write are the documents below and, in the last step, the application profile.
- Read only what the user points you to (their reviews, brag notes, commit history). Don't go searching company systems.
- Use only facts from the user and those files. Never invent or estimate one, numbers included: write `[ADD: what's missing]` instead.
- Use your own words. Never copy text, code, diagrams or links from company material.
- Leave out:
  - internal names of projects, products, systems, tools, teams and code repositories (say what the thing does: "an internal payments ledger")
  - names of customers, partners, vendors and other people
  - revenue, cost, traffic, usage and headcount figures that aren't public (say "much faster" or "company-wide" instead)
  - unreleased work, roadmaps and strategy
  - security details, incidents, legal matters and credentials
- The employer's name, the user's job titles and already-public facts are fine. When unsure, leave it out and ask.
- A document already in the folder is the user's own: keep what's in it, show what you'd add or change, and save only after they approve.

## Steps

1. Ask where to create the `reference/` folder (suggest `~/reference`, outside any code repository) and which files, if any, to read.
2. Ask about their roles and rough dates, the major projects they worked on or led, and any accolades or awards.
3. Write the documents below in order, one at a time, skipping any the user doesn't want. For each:
   - Reuse what you've already learned, and ask only for what it still needs.
   - Draft it, then reread every line against the rules as if a competitor will read it.
   - Show the draft, listing what you generalized, left out or are unsure about. Save it only after the user approves.
4. Last, offer to set up their application profile, the answers that go on application forms. Say first that it holds personal details and job-search preferences, so on a work computer they may rather do it later on their own computer. If they want it now, follow the `application-profile` skill, saving `profile.yaml` in the same `reference/` folder.

## Documents

### Career record: `reference/career-record.md`

```markdown
# Career record

## Timeline
| When | Role | Employer | Highlight |
|---|---|---|---|

## Major projects
### <plain description of the project> (led | contributed)
- When:
- Overview: the problem, the approach and the outcome
- My part:

## Accolades and awards
- <year>: <award, described generically>, for <what it recognized>
```

### Project write-ups: one file per major project

Name each file after a plain description of the project, such as `reference/payments-ledger-migration.md`.

```markdown
# <plain description of the project> (led | contributed)
- When:

## Problem
## Approach
What was done, what else was considered and why this was chosen.
## My part
## Outcome
```

### Brag doc: `reference/brag-doc.md`

Their wins, newest first. Ask about those the projects don't show too, such as mentoring, fixes and better ways of working.

```markdown
# Brag doc

## <employer>, <job title>
### <year or half-year>
- **<the win>.** What they did and what changed, with a number where the rules allow one.
```

### Behavioral stories: `reference/behavioral-stories.md`

Ask for one story at a time, starting with a disagreement, a failure, leading without authority and an unclear problem. Refer to other people by role.

```markdown
# Behavioral stories

## <theme>: <short title>
**Situation.**

**What I did.**

**Result.**

**What I learned.**
```
