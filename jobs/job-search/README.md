# job-search

Six AI agent skills (SKILL.md) that do the busywork of finding and applying for software engineering jobs, plus the folder layout they read and write. They're part of the Eng Job Kit site: its **Jobs > AI skills** page explains each skill, and its **Copy skill** button copies the skill's whole text from this folder, to paste into your AI agent. There is nothing to download or install.

- **career-record**: writes a reference folder with a record of your career (major projects worked on or led, an overview of each, a brief timeline, awards), a write-up per major project, a brag doc and behavioral stories, leaving confidential detail out, then offers to set up your application profile. It's made to run on your work computer.
- **resume-review**: takes your current resume, your reference docs and links to the jobs you want, and writes a new, improved resume to `resumes/`, with a review of what the jobs ask for, what changed and what's still missing. It uses only facts from your materials, and **never edits your original.**
- **job-find**: searches LinkedIn and Indeed in your browser for jobs posted in the last day (or 3, 7 or 14) that match your target roles and locations, reading only the results pages. It ranks them by fit to your resume (graded strong, good or weak from what each results card shows), then by how recently they were posted, then by pay, and saves the top ones (at most 15, unless you ask for another max) to a file in `postings-raw/`. Upload that file to the site's **Shortlist** page (the **Upload results here** link on the skill's card), which cleans and merges the postings so you can save the ones worth applying to and dismiss the rest. **It never applies or saves a job.**
- **job-apply**: asks where your reference folder and profile are (with no profile yet, it asks you the questions and writes it) and which job links to apply to. For each, it reads the posting, checks the location against yours, fills the application in Chrome (contact details, work authorization, self-ID, resume upload), drafts written answers and cover letters from your own docs, logs it in a tracker, and **stops before Submit** so you can review. It only uses facts you've written down and leaves `[ADD: ...]` placeholders for anything it doesn't know.
- **job-contacts**: finds a recruiter, an engineer and the likely hiring manager on LinkedIn and drafts a connection note and follow-up for each. **It never sends anything.**
- **interview-prep**: researches how a company interviews (the loop, behavioral, coding and system design rounds), plus its culture and recent news, with five research agents. It writes a sourced study guide with a short answer to "Why this company?" that matches your resume and stories to the company, maps likely behavioral questions onto your stories and links the Eng Job Kit study pages. On the AI skills page, pick an application from your tracker to add what your emails say about the loop.

A seventh skill, **application-profile**, asks the questions that make `profile.yaml`. It has no card of its own on the site: job-apply starts with it and career-record ends with it, so each one's copied text includes it.

Finding postings, filling forms and searching LinkedIn need your agent connected to Chrome, signed in to your accounts. Reading reference docs from Google Drive needs Google Drive access for your agent. interview-prep writes its guide as a doc when your agent has a docs connector, and as a markdown file in `guides/` otherwise.

## Layout

```
skills/               the seven skills, one SKILL.md folder each (tracked)
profile.schema.json    allowed values for the profile's fixed-answer fields (tracked)
examples/              fake data showing the files the skills read and write (tracked)
  reference/             profile template, a fictional resume, a brag doc,
                         behavioral stories and a design write-up
  applications/          one worked application: job.md, answers.md, contacts.md, fill-log.md
  tracker.csv            a sample tracker
  postings.json          sample Shortlist data (fictional companies, example.com links)

reference/             your profile, resume, stories and docs  ┐  gitignored:
job-paths.json         where your reference folder and profile │  personal data stays
applications/          one folder per job                      │  on your machine
tracker.csv            your applications                       │
resumes/               new resumes resume-review wrote         │
guides/                interview study guides written as files │
postings-raw/          one file per job-find run               ┘
```

The layout of your own files is the same in whatever folder you start your agent in; by default it's `job-search/` in your home folder.

Everything personal lives in the gitignored paths. The skills and `examples/` contain no real names, contact details or employer material, so the repo is safe to push. Check `git status` before committing anyway. A reference folder or profile you keep somewhere else isn't covered by this folder's `.gitignore`.

## Setup

1. Make a reference folder: your resume PDF, plus material for written answers, such as a career record, a brag doc (your wins, with numbers), behavioral stories (situation, the actions you took, result, lesson) and high-level project write-ups. Markdown, PDF, .txt and .docx all work. career-record writes all of these but the resume. See `examples/reference/` for the shape. `reference/` in this folder is the default.
2. On the site's AI skills page, press **Copy skill** on **Fill in applications** and paste it into your AI agent. (If you cloned this repo, you can install the folders in `skills/` as agent skills instead: see below.)
3. It asks for three things: the reference folder, the profile file and the job links. If there's no profile yet, it asks you the questions (contact details, acceptable locations, work authorization, voluntary self-ID, where `decline` is always fine, target roles and resume) and writes `profile.yaml`. It saves both locations in `job-paths.json`, so next time you only confirm them and the other skills use the same ones.

To write the profile by hand instead, copy the template and replace every value:

```sh
mkdir -p reference && cp examples/reference/profile.yaml reference/
```

Fixed-answer fields take a key such as `us_citizen` or `not_a_protected_veteran` rather than free text, and yes/no answers are `true` / `false`; the allowed keys are listed in the example and defined in `profile.schema.json`. With the [YAML extension](https://marketplace.visualstudio.com/items?itemName=redhat.vscode-yaml) installed, VS Code validates `reference/profile.yaml` against that schema and offers the choices as you type. The skills won't fill a form while the profile still has the example's values. Google Docs to draft answers from go in `reference_docs`.

### Building the reference folder on a work computer

The career-record skill stands alone: on the work computer, open the AI skills page, copy **Record your career** and paste it into your agent there. It writes `reference/career-record.md`, a write-up per major project, `brag-doc.md` and `behavioral-stories.md`, showing you each draft before saving, and keeps what's already in those files. Last, it offers to write your profile, which holds personal details, so you may rather do that on your own computer. It's told to leave out internal names, customers, non-public figures, unreleased work and security detail, but it can't guarantee that: use it only with an AI tool your employer allows, read the files yourself, and follow company policy before they leave that computer.

### Installing the skills from a clone

Pasting needs none of this. If you've cloned the repo and would rather your agent keep the skills installed, link them into your agent's personal skills folder and keep this folder at `~/job-search` (or set `JOB_SEARCH_DIR` to wherever it is). Set the first line to your agent's personal skills folder:

```powershell
# Windows (junctions need no admin rights)
$skills = "$HOME\path\to\agent\skills"
foreach ($s in "application-profile", "career-record", "resume-review", "job-find", "job-apply", "job-contacts", "interview-prep") {
  New-Item -ItemType Junction -Path "$skills\$s" -Target "$PWD\skills\$s"
}
```

```sh
# macOS / Linux
skills=~/path/to/agent/skills
for s in application-profile career-record resume-review job-find job-apply job-contacts interview-prep; do ln -s "$PWD/skills/$s" "$skills/$s"; done
```

## Use

After pasting a skill, or with it installed, just say what you want:

- `/job-find` or "Find backend jobs posted this week in Denver": job-find searches both sites and saves a file to upload to the Shortlist page.
- `/job-apply`, or "Apply to these: \<link\> \<link\>": job-apply confirms your reference folder and profile, then fills each link's application and leaves its tab open on the filled form.
- "Draft answers for these questions: ...": job-apply drafts them without filling a form.
- `/career-record` (on the work computer): writes the documents for your reference folder, then offers the profile questions.
- `/application-profile`: writes or completes your profile on its own.
- `/resume-review`, or "Improve my resume for these jobs: \<link\> \<link\>": a new resume and a review of the changes.
- "Find me people to talk to at Northwind about the payments role": job-contacts on its own.
- "I submitted the Northwind one" / "What have I applied to?": tracker updates and listing.
- `/interview-prep Northwind`: a study guide for Northwind's interviews. The AI skills page adds the role, status and your email context to what it copies.

The slash commands work only for installed skills. The AI skills page puts what you type ahead of the copied skill, so you don't have to remember any wording.

### Batches that can't skip a step (from a clone)

Working through several links in one conversation lets steps slip (a form gets filled but never logged). `apply.py` runs each step as its own short, headless agent and then checks the file the step must leave behind. It's for a clone of the repo with the skills installed: the site doesn't offer it, and the pasted skills never use it. It needs an agent that runs from the command line without a chat window (below). Anything missing is retried, then reported as FAILED. The tracker row is written by the script, not left to an agent.

```sh
python skills/job-apply/scripts/apply.py run <link> <link> ...   # read, fill, log for each
python skills/job-apply/scripts/apply.py audit                   # which applications are missing which step
python skills/job-apply/scripts/apply.py backfill                # run the missing tracker step
```

| Step | Leaves behind | Done when |
|---|---|---|
| read | `job.md` | at least 500 characters, in an application folder |
| fill | `fill-log.md`, plus `answers.md` if the form had written questions | both exist |
| log | a row in `tracker.csv` | the row has a folder and a status |

The script's agents can't ask you anything, so run `/job-apply` once first: that saves where your reference folder and profile are.

**Set up your agent first.** Set `JOB_SEARCH_AGENT` to the command that runs your agent non-interactively, with access to your Chrome, as a JSON list. Each step's prompt goes to it on stdin, or in place of a `"{prompt}"` argument if the command has one. The agent must print its answer on stdout, ending with the JSON object the prompt asks for.

```sh
export JOB_SEARCH_AGENT='["my-agent", "--headless", "{prompt}"]'   # PowerShell: $env:JOB_SEARCH_AGENT = '...'
```

- **Safe to re-run.** A step whose check already passes is skipped, so re-running the same command after a failure only does the missing work. `--dry-run` shows what would run.
- **A blocked form is still logged.** Sign-in pages, CAPTCHAs and the like leave the application `in-progress` with what you need to do listed.
- **One agent at a time**, because they share your Chrome.
- **Nobody can answer prompts**, so a site Chrome hasn't been approved for fails that step instead of waiting. The report includes the denial; approve the site and re-run.
- **Options:** `--only read,fill` (or `log`, ...) to run some steps, `--retries`, `--timeout` (minutes per step, default 40). Run with `-h` for the rest.

The tracker is a plain CSV that opens in Excel. You can also run the script directly:

```sh
python skills/job-apply/scripts/tracker.py list
JOB_SEARCH_DIR=examples python skills/job-apply/scripts/tracker.py list   # the sample data
```

## How the skills find your data

They look for the job-search folder in this order: `$JOB_SEARCH_DIR`, then the current directory if it has `job-paths.json`, `profile.schema.json` or `reference/profile.yaml`, then `~/job-search`. The batch runner's scripts also check the kit they live in before falling back to `~/job-search`.

`job-paths.json` there names your reference folder and profile; without it they are `reference/` and `reference/profile.yaml`. A relative `resume.path` in the profile is looked up in the reference folder, then in the job-search folder.

## Ground rules the skills follow

- Never click the final Submit button, and never tick terms, privacy-policy or attestation boxes. You do those. The only consents the skills answer for you are the SMS-contact and AI-review ones you set in `consents` in your profile.
- Never send LinkedIn requests or messages, and keep LinkedIn browsing light (about 6–8 page loads per company).
- When the profile or resume doesn't answer a form question, leave it blank and list it for you rather than guess.
- Questions that carry an anti-AI instruction ("start with the word kiwi", "answer in all lowercase") get a draft in `answers.md`, but the skills never type them into the form. You enter those yourself.
- Keep employer-confidential detail from reference docs out of drafted answers, and out of everything career-record writes.
