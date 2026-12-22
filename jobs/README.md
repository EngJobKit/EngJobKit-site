# Job search

Live: https://engjobkit.com/jobs/

Tools for the job search, on one page of the site:

- **Tracker** (`#/`): finds your job applications in your Gmail and shows each one with the status
  from the company's latest email (applied, assessment, scheduling, interviewing, offer,
  rejected, ...), a chart of applications over time, the flow of statuses, and each application's
  email trail. Statuses come from rules in Python, not AI. You can set a status yourself, hide
  something that isn't an application, and hand any application to an AI skill. One that is
  waiting on an assessment or an interview also links to **Plan your practice**, the practice
  section's day-by-day plan (`../practice/#/plan?app=...`), which reads the application from this
  browser's storage.
- **AI skills** (`#/skills`): six agent skills that improve your resume, find postings and do the
  busywork of applying, in three sections (Search-prep, Search, Interview-prep). One "Before you
  start" list covers the agent and the reference docs to collect; each skill's card takes any
  details, shows a badge for each third-party account it needs, and its **Copy skill** button
  copies the whole skill, to paste into your AI agent. Nothing is downloaded or installed. The page asks for nothing personal (the job-apply and
  career-record skills collect your profile when you run them) and never runs a skill: your agent does, on your
  computer.

The job-find skill's card has an **Upload results here** link to the **Shortlist** page
(`#/shortlist`, `web/shortlist.js`), which isn't in the nav. You upload the files the skill saves
(or load the sample, `job-search/examples/postings.json`); the page never searches on its own. The
postings from LinkedIn and Indeed add up without duplicates, those new in your latest upload are
tagged, and you save the ones worth applying to or dismiss the rest. Each list is ranked by the
fit to your resume that the skill graded (strong, good, weak), then the posting day, then pay;
postings missing one of these go after those that have it. A job the tracker has an
application for (same company and title) moves to the Applied list. One button hands the saved
postings to the job-apply skill, and charts of the results fold out below the list. `#/finder`, the
page's old address, still opens it.

It also has an **Open jobs** page (`#/open`, `web/open.js`), which isn't in the nav while it has no
listings: it's just the address employers write to to post a position (`CONTACT_EMAIL`; the
footer's email button on every page links to the same address). When there is a listing, add the
page to `topnav()` in `web/ui.js`.

## How it works without a server

**Gmail.** Each visitor copies a short Google Apps Script into their own account and runs it there
(the Get your mail page, `#/gmail`, walks through it: about five minutes, no Google Cloud project).
It saves their job mail to their own Drive as a JSON file, which they download and import into the
page. The page never signs in to Google, and nobody's mail passes through anyone else's app or
server.

- The script is `web/apps-script/`. Visitors copy a template project that holds those files
  (`TEMPLATE_URL` in `web/mail-import.js`), then paste one of them over their copy: `Search.gs`,
  which the page shows with their Gmail search written in. The manifest (`appsscript.json`) limits
  the script to reading mail (`gmail.readonly`) and to the Drive files it creates (`drive.file`).
  Google shows an "unverified app" warning when it's first authorized (expected: the copy is
  theirs).
- A file holds each message as the Gmail API returns it (`format=raw`), so the page parses it with
  the tracker's own Python.
- An export is one file. Gmail allows each user 15,000 quota units a minute and a message costs 5,
  so the script fetches up to 2,500 a minute; Apps Script stops a run after six minutes, so it stops
  at four and a half and saves what it has. It remembers how far an unfinished export got and the
  file's Drive id, so running it again carries on and adds to that file (read back with
  `Drive.Files.get(id, {alt: "media"})`, rewritten with `Drive.Files.update`). Once an export is done
  it forgets, so the next run saves all the mail the search finds again, old and new, to a new file.
  A changed search starts over; so does running `startOver`. A file isn't split by size, so a very
  large export with many attachments could run into Apps Script's memory limit.
- Importing merges by message id, so importing a file twice changes nothing.

**The template project.** It is made and updated by hand; nothing in the repo or the deploy touches
it.

1. At script.google.com, create a project named "Job tracker mail export". In Project Settings,
   tick **Show "appsscript.json" manifest file in editor**.
2. Paste `appsscript.json` and `Code.gs` over the project's files, add a script file named
   `Search` and paste `Search.gs` into it, then save. Leave the search empty and don't run it:
   anyone with the link can read the project.
3. Share it with **Anyone with the link** as **Viewer**, and put its Overview page's address in
   `TEMPLATE_URL`, without the `/u/<number>` part the browser adds for your account.

After changing a file in `web/apps-script/`, paste it into the template again. Copies people have
already made keep the old version until they make a new one, which exports everything again.

**Sorting the mail.** `tracker/job_tracker.py` runs in the page in Pyodide (CPython in
WebAssembly, the same build the practice section uses), in a Web Worker. `gmail_message.py`
turns Gmail's raw messages into records, and `tracker_api.py` is the JSON-in, JSON-out surface
the page calls.

**Storage.** Mail, applications, settings, the statuses you set, uploaded postings and which of
them you saved or dismissed stay in the browser's IndexedDB (database `engjobkit-jobs`). Export and Import (on the Get your mail page)
move them between browsers; the export holds the full text of your job emails, so keep it private.
The script's files hold it too, and can be deleted once imported.

**The skill text.** The build writes `skills.json`: for each skill, its `SKILL.md` followed by
every file it names, taken from the list in `build.py`. The Copy skill button puts your details in
front of that text. An agent gets the text alone, so no skill may call a script or ask for a
download (a test checks this), and each tells the agent to install nothing.

**The AI agent.** A static page can't drive your agent or your browser, so it hands off text to
paste. The skills that fill forms and search LinkedIn and Indeed need the agent connected to
Chrome. The same goes for the Shortlist: the job-find skill searches in your Chrome and saves what
the results show, and the page does the rest when you upload it. `tracker/postings.py`, run in the
same Pyodide, works out dates, pay and workplace, and merges the postings without duplicates.

## Layout

```
web/          the page: jobs.js (router), tracker.js, shortlist.js + shortlist-data.js, skills.js +
              prompts.js, setup.js (Get your mail, settings, export/import), mail-import.js (reading the
              script's files), apps-script/ (the export script), open.js (Open jobs), store.js
              (IndexedDB), python.js + tracker-worker.js + tracker-py.js (Pyodide), ui.js, jobs.css,
              example-graphs.png (a screenshot of the graphs for made-up applications, shown before
              any mail is imported; retake it when the graphs change)
tracker/      job_tracker.py (the rules; also a command-line tool), gmail_message.py, postings.py
              (the Shortlist's cleanup), tracker_api.py
job-search/   the AI skills' text and example files (see its README)
tests/        Python tests; tests/js/ runs the built page's modules and the tracker in Pyodide in Node
build.py      writes site/jobs/ (the root build.py calls it)
```

The tracker also runs on its own, on a file the page's Export button saved:

```
python jobs/tracker/job_tracker.py scan job-tracker-2026-11-26.json --since 2026-09-01 --format csv
```

## Rules for this folder

- No real people's names or email addresses, and no real employers, in code, tests, examples or
  docs: use `example.com` / `.example` addresses and fictional companies (Northwind, Contoso,
  Fabrikam, ...).
- Services the tools depend on can be named (Gmail, LinkedIn, the applicant tracking systems).
  Coding-assessment platforms are not named: the tracker learns them from the "Assessment and
  interview services" setting, which each visitor fills in.
- Personal job-search data never goes in the repo. The kit's `.gitignore` keeps out its
  `reference/`, `applications/`, `resumes/`, `guides/` and `tracker.csv`, the root `.gitignore` keeps out
  `emails*.json`, `applications*.json` and exports, and `build.py` takes only the kit files it
  names, so a personal folder in it never reaches the site.

## Tests

From the repo root, after `python build.py`:

```
.venv\Scripts\python -m unittest discover -s jobs\tests   # the rules, the parsing, the build and the skill text
node --test "jobs/tests/js/*.test.mjs"                     # the Python in Pyodide, the copied text, the export script
```
