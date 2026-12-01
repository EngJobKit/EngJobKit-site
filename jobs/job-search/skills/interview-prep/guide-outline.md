# The study guide

One guide per company, titled `<Company> Interview Guide` (the company as the prompt names it). Written for the user to study from in the days before a loop: plain, specific, every candidate-reported claim dated and sourced.

## Starting it

**As a doc** (with a docs connector): the title, a line `As of <date>`, then one placeholder per section, in the order below, saying what it will hold. Put "(research running)" at the end of a placeholder while its agent is still out. Give the user the doc's link.

**As a markdown file** (`guides/<company-slug>-interview-guide.md`): `# <Company> Interview Guide`, a line `As of <date>`, then each section's heading with `_Research running._` under it, replaced as each section is filled.

| Section | What it will hold |
| --- | --- |
| `lead` | At a glance: the loop in two sentences and the three things to prepare first |
| `s1` | The loop: each round, its format and what it tests, from your emails and candidate reports |
| `s2` | Why {Company}: an answer to say aloud, matching your experience to {Company}'s values, culture and recent news |
| `s3` | Behavioral: {Company}'s values, the questions candidates report, and which of your stories answers each |
| `s4` | Coding: the assessment format, reported problems with links, and a practice order |
| `s5` | System design: prompts drawn from what {Company} builds, and what interviewers grade |
| `s6` | Questions to ask them, and a prep checklist |
| `s7` | Sources: every page the research opened, with its date and what kind of source it is |

## Filling it

Replace each section's placeholder with `## <heading>` and its body, in the doc or the file. Fill a section as soon as its agent reports; fill `lead` last.

**Lead** (no heading): 2-3 sentences. The loop's shape with dates, then the three highest-value things to prepare. Example: "Your loop is four 1-hour video rounds on Nov 19, 20 and 24. Prepare ..."

**`## The loop`** (from brief 1 + the emails)
- First sentence: the stages done and what is left, with dates.
- A table: `Date | Round | Interviewer title | Format | What it likely tests`. Dates and titles come from the emails; "likely tests" comes from candidate reports and says so. If the emails don't give a schedule, use the stages candidates report instead.
- 2-4 bullets: decision process, rules (NDA, no AI tools, the coding tool), anything official about the process, each linked.
- Never: meeting links, passwords, phone numbers, interviewer or recruiter names, requisition or candidate ids.

**`## Why {Company}?`** (from briefs 2 and 5 + the posting, the resume and the user's stories; fill it once both agents have reported)

Short to medium: under 350 words in all, in three parts.

1. The answer, ready to say aloud: 120-180 words (about a minute), first person. In order: one specific thing about {Company} that draws them (the team's work or a recent development); the experience of theirs that connects to it, with its result; a value or way of working they share, shown by something they did rather than by naming the value; what they want to do in this role.
2. What it draws on, a table: `Angle | At {Company} | From your background`, with the rows `The work`, `Values and culture` and `Recent news`. "At {Company}" is one dated, linked fact. "From your background" names the job on the resume, the project or the story that matches it. Drop a row with no real match instead of stretching one.
3. Before you say it, 1-3 bullets: any `[ADD: ...]` to fill, news to recheck on the day, and any bad news worth knowing (layoffs, lawsuits, outages), linked.

Rules for the answer:
- Facts about the user come only from their resume, profile, reference docs or own words. Never invent a motivation or a tie to the company: write a placeholder such as `[ADD: have you used the product? what stood out?]`.
- Facts about the company come from official or press sources. Candidate and employee accounts can shape what to ask, not what to claim. Bad news stays out of the answer.
- Keep employer-confidential detail from their documents out: describe the work the way a public resume would.
- Plain and specific: no "thrilled", "passionate", "excited", "leverage", "great culture" or "industry leader". Rewrite any sentence that would be just as true of a competitor.
- If this application's `answers.md` already says why this company, build on it, so what they say matches what they sent.
- No resume or stories to read: drop the "From your background" column, put `[ADD: ...]` where their experience goes, and say in one line what to add to the reference folder.

**`## Behavioral`** (from brief 2 + the user's stories in `reference/`)
- First sentence: how behavioral is assessed (its own round or folded into each round).
- The company's values, each one line, linked to the official page.
- A table: `Likely question | Value it probes | Your story | Reports`. "Your story" names the user's story that best fits the question, by the title it has in their stories file. 8-12 rows, most-reported first. "Reports" = count and newest date ("3, Oct 2026"). No stories in `reference/`: drop the column and say in one line that adding behavioral stories (situation, action, result) lets the guide match questions to them.
- One line on what reportedly separates senior answers.

**`## Coding`** (from brief 3)
- First sentence: format and tool (live shared editor, online assessment, language rules).
- A table of reported problems: `Problem | Topic | Difficulty | Reports`, the problem cell linked (to the problem on a public practice site where one exists, else the report). Newest and most-reported first, 8-20 rows.
- Topic frequency in one sentence, not a chart, unless there are 5+ topics with real counts.
- A practice order as `- [ ]` tasks (6-10), easiest-value first. Link the Eng Job Kit pages below where a topic matches.

**`## System design`** (from brief 4)
- First sentence: whether and where design shows up at this level, and the format.
- Reported prompts (bullets, each dated and linked).
- A table: `Likely prompt | The {Company} system behind it | What makes it hard`, 4-6 rows, built from the engineering blog findings, each system linked.
- What interviewers grade, one line. Link the matching Eng Job Kit design pages below once, at the end.

**`## Questions to ask and checklist`**
- 4-6 questions for the interviewers, tied to what the research found (team, systems, recent news, how success is measured).
- `- [ ]` prep tasks with the date they're needed by, ending with day-of items (test the coding tool's link, a quiet room, no AI tools unless allowed).

**`## Sources`**
- Every page an agent opened, one bullet each: `[title](url) · date · official | press | employee | candidate`. Official first, then press, then the rest; newest first within each. Note sites that blocked fetching.
- If an earlier guide for this company exists, link it here and in the lead.

## Eng Job Kit pages to link

The study pages and timed practice on the Eng Job Kit site. Link the specific page that matches a topic, not the list.

| Topic | Page |
| --- | --- |
| How to approach a coding problem | https://engjobkit.com/practice/#/algo/learn/approach |
| Big O and complexity | https://engjobkit.com/practice/#/algo/learn/complexity |
| Data structures (hash maps, heaps, trees, graphs) | https://engjobkit.com/practice/#/algo/learn/data-structures |
| Problem patterns (two pointers, sliding window, BFS/DFS, intervals, ...) | https://engjobkit.com/practice/#/algo/learn/patterns |
| Dynamic programming | https://engjobkit.com/practice/#/algo/learn/dynamic-programming |
| Timed algorithm problems | https://engjobkit.com/practice/#/algo |
| Multi-level coding assessment practice (build and extend a small system) | https://engjobkit.com/practice/#/coding |
| System design: the interview framework | https://engjobkit.com/practice/#/design/framework |
| System design: networking and APIs | https://engjobkit.com/practice/#/design/learn/networking |
| System design: data (storage, indexing, sharding, replication) | https://engjobkit.com/practice/#/design/learn/data |
| System design: building blocks (caches, queues, load balancers) | https://engjobkit.com/practice/#/design/learn/building-blocks |
| System design: reliability and correctness | https://engjobkit.com/practice/#/design/learn/reliability |
| Timed system design questions | https://engjobkit.com/practice/#/design |

## Check before calling it done
- Nothing a single candidate reported is written as fact; counts and dates are visible.
- In the Why answer, every claim about the company is linked in the section, and every claim about the user is in their materials or is an `[ADD: ...]`.
- No personal data from the emails beyond dates, round types, interviewer titles and the tool named.
- Every table cell is filled or the column is dropped; no "n/a".
