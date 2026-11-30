---
name: career-record
description: Create a reference folder with a record of the user's career (major projects worked on or led, an overview of each, a brief timeline, accolades and awards) with confidential information left out, meant to be run on a company computer. Use when the user runs /career-record, or asks to record their projects, work history or awards for later use in resumes and applications.
---

# Career record

Write `reference/career-record.md`: what the user has done, worded so that it's safe for someone outside the company to read. This usually runs on a work computer, so keeping confidential information out matters more than detail.

First, tell the user: use this only if their employer allows this AI tool for work material, and check company policy before copying the file off this computer.

## Rules

- Send nothing anywhere: no web searches, uploads, email, messages or connectors. The only thing you write is this file.
- Read only what the user points you to (their reviews, brag notes, commit history). Don't go searching company systems.
- Use your own words. Never copy text, code, diagrams or links from company material.
- Leave out:
  - internal names of projects, products, systems, tools, teams and code repositories (say what the thing does: "an internal payments ledger")
  - names of customers, partners, vendors and other people
  - revenue, cost, traffic, usage and headcount figures that aren't public (say "much faster" or "company-wide" instead)
  - unreleased work, roadmaps and strategy
  - security details, incidents, legal matters and credentials
- The employer's name, the user's job titles and already-public facts are fine. When unsure, leave it out and ask.

## Steps

1. Ask where to create the `reference/` folder (suggest `~/reference`, outside any code repository) and which files, if any, to read.
2. Ask about their roles and rough dates, the major projects they worked on or led, and any accolades or awards.
3. Draft the record in the format below.
4. Reread every line against the rules as if a competitor will read it. Show the draft, listing what you generalized, left out or are unsure about. Save it only after the user approves.

## Format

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
