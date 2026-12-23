# Eng Job Kit: interview practice

Live site: https://engjobkit.com/practice/ (the whole app: your code runs in the browser)

This is the practice section of the repo. The site's other section, the job tracker and AI
skills, is in [../jobs/](../jobs/README.md); [the root README](../README.md) covers both and the
build. Commands below run from this folder (`cd practice`), with the virtual environment at the
repo root (`..\.venv`).

Practice for four kinds of software engineering interview: 90-minute, four-level coding
assessments, classic algorithm problems against a 20 to 40-minute clock, 45-minute system design
rounds, and behavioral rounds you answer out loud. You write code in Python, Java or C++. An AI
interviewer can sit in on any of them. History says what to practice next, and an interview plan
lays the work out day by day. The algorithms and system design sections also have foundations
pages to study from, with diagrams, and tech investigations study one technology at a time through
a small project you can run.

## Overview

### Coding assessments

A common way to screen software engineers is a 90-minute coding assessment. Instead of a set of
separate puzzles, it gives you one realistic task, such as an in-memory database or a bank, split
into four levels. Each level adds requirements to the same class, and you only see a level after
passing the one before it. Pace matters, and so does a design that still holds up when the later
levels arrive.

Practicing in a plain editor leaves out most of that pressure: the clock, levels you can't read
ahead, and tests you can't see. This app recreates those conditions in your browser. Afterwards it
shows where your time went against a pacing target for each level.

It comes with ten problems. Each has four levels, shown and hidden tests, hints, a solution
analysis and a reference solution in Python, Java and C++:

- In-memory file store
- Banking ledger
- Rental booking calendar
- In-memory database
- Worker time tracker
- Transactional key-value store
- Inventory and point of sale
- Rule chain validator
- Job pipeline scheduler
- Rolling-window metrics

To add your own, see [Developing](#developing).

### Algorithms

The algorithms section practices the classic data structures and algorithms round. You get one
problem and write a `Solution` class (or, for a class design, the class it names) in Python, Java
or C++. The clock is 20 minutes for Easy, 30 for Medium and 40 for Hard. **Run** checks your code
against the examples. **Submit** adds hidden tests, from edge cases to inputs big enough that only
an efficient algorithm finishes in time. So a correct brute force still fails. Afterwards the
review shows hints and an explanation with diagrams, which includes the commented reference
solution in each language.

It comes with 308 problems (74 Easy, 196 Medium, 38 Hard), the ones asked most often in interviews,
on hashing, strings, two pointers, sliding windows, binary search, intervals, linked lists, stacks
and monotonic stacks, heaps, trees, tries, graphs, shortest paths, union-find, backtracking, math,
bit manipulation, greedy choices and dynamic programming. Fifteen are class designs, such as an LRU
cache: you write the class, and each test creates one object and calls its methods in order.
Filter them by difficulty, pattern or status, or start a random one.

### Foundations

Both the algorithms and the system design sections start with foundations pages: study notes
with diagrams (data-structure drawings, flowcharts, sequence and state diagrams) on what the
questions build on.

| Algorithms | System design |
|---|---|
| How to approach a problem | Networking and APIs |
| Big O and complexity | Data |
| Data structures toolbox | Building blocks |
| Problem patterns | Reliability and correctness |
| Dynamic programming | |

Every algorithm explanation links to the sections it builds on. Every system design question
lists the sections to review in its hints, and its reference design links to them inline. The
pages are plain markdown files; [docs/writing-content.md](docs/writing-content.md) explains how
to edit them.

### System design

The system design section practices the 45-minute design round. You get one deliberately vague
prompt and design it on one whiteboard of text, shapes, lines and arrows. The framework guide
teaches seven steps to work through, READDDD: requirements, estimates, API, data model, diagram
(high level), deep dives and done (wrap-up). An [AI interviewer](#the-ai-interviewer) answers
questions or asks its own, and you can record yourself talking it through (sound only).
Afterwards you compare your board with a reference design and tick a self-review checklist: that is
your score. The interviewer can also write feedback on the board and what you said.

It comes with fifteen questions. Each has hints, key points to check yourself against and a reference
design:

- URL shortener
- Rate limiter
- News feed
- Chat and messaging
- Booking and availability calendar
- Proximity and listing search
- Payments system
- Video upload and streaming
- Notification system
- Search autocomplete
- Web crawler
- Distributed key-value store
- File storage and sync
- Ride hailing
- Ad click aggregator

A framework guide (System design > Read the framework guide) explains what each step should
produce, what interviewers grade and the common mistakes, with a worked example.

### Behavioral

The behavioral section has 20 questions on eight themes (conflict, leadership, failure, ambiguity,
impact, growth, collaboration and motivation). Answer one, or a round of several on different
themes, out loud or in writing, about seven minutes each. The review shows what interviewers
listen for, what a senior answer adds, the usual mistakes and an example answer. A guide covers
how to build and tell a story.

The **story bank** holds your own stories by theme, so each question shows the ones that fit it.
Write them in the app, or import the `behavioral-stories.md` that the Job search section's
career-record skill writes.

### Tech investigations

Each tech investigation (Tech in the top bar) studies one technology through a small, complete
project in `tech/`. Its page shows every file of the project with the file's own comments, and
explains the choices: what is current best practice, what it replaces, the common mistakes, the
questions an interviewer would ask, and exercises. The code on the page is read from the project
when the site is built, so it is always the code that runs. A file browser (the Files tab) has the
whole finished project as a folder tree, every file in full with line numbers, and links back to
the sections of the guide that explain it. Nothing is timed or graded.

- **React: fetching data the modern way** (`tech/react-swapi/`): a Star Wars character browser
  on [SWAPI](https://swapi.dev), with search as you type, pagination and a detail page. It uses
  React 19 with the React Compiler, TypeScript, TanStack Query, React Router, Zod, and Vitest
  with Testing Library and MSW. It also has a version of the data fetching written with only
  `useEffect`, for interviews that don't allow libraries. To run it you need Node 22.22 or newer:

  ```
  cd tech\react-swapi
  npm install
  npm run dev      # http://localhost:5173
  npm test
  ```

- **LLM systems: an agent that triages security alerts** (`tech/llm-triage/`): synthetic login
  telemetry with attacks hidden in it, a DuckDB pipeline to point-in-time features, a risk model
  that raises alerts, hybrid retrieval over a team's runbooks, a Claude agent that investigates
  an alert with read-only tools and proposes a verdict for a person to approve, and an MCP server
  with the same tools. The page covers how LLM calls work and what they cost, RAG, agent best
  practices, MCP, feature engineering and large-scale data processing. Everything runs offline
  by default (`--model claude` calls the API). You need Python 3.12 or newer and
  [uv](https://docs.astral.sh/uv/):

  ```
  cd tech\llm-triage
  uv sync
  uv run triage generate
  uv run triage pipeline
  uv run triage investigate alr_e1ee1bf77f
  uv run pytest
  ```

- **Machine learning for online mapping: classical and deep** (`tech/online-mapping/`): a
  simulated truck with noisy odometry, GPS and LiDAR, and a pipeline that maps the lane lines,
  markings, poles and signs around it and reports what has changed since an older map. The page
  covers the classical half (fundamentals and evaluation, robust fitting, clustering, seven
  classifiers, Kalman and particle filters, pose graphs, data association and map metrics),
  each technique written out in NumPy and checked against scikit-learn and SciPy, and the deep
  half in PyTorch: a vector-map transformer trained with a Hungarian set loss and fused with an
  out-of-date prior map, diffusion and flow-matching models of the road ahead, and what
  deploying them costs. You need Python 3.12 or newer and uv:

  ```
  cd tech\online-mapping
  uv sync
  uv run staticmap drive
  uv run staticmap models
  uv run pytest
  uv sync --extra deep           # adds CPU PyTorch (about 200 MB)
  uv run --extra deep staticmap vectormap   # about 5 minutes on a laptop CPU
  uv run --extra deep staticmap generate    # about 2 minutes
  ```

## Start

Open https://engjobkit.com/practice/. There's nothing to install: the whole app runs in the
browser. Opening a session starts loading its language in the background. The first time, the
browser downloads about 25 MB for Python and ruff, 8 MB for Java or 40 MB for C++; after that
they come from its cache.

### Running a local copy

To practice offline, or to see content changes before you push them, build the site and serve
it. It needs Python 3.12 or newer, and Node 22 or newer: the build precompiles the C++ standard
headers with the same clang the browser runs. From the repo root:

```
python serve.py    # makes .venv if needed, builds site/, opens http://127.0.0.1:8765/
```

That builds the whole site: the landing page, this section in `site/practice/` and the Jobs section
in `site/jobs/`. `--no-build` serves the last build again, and `--port 9000` and `--no-browser`
change how it serves. To only build `site/` (gitignored), run `.venv\Scripts\python build.py`.
`tools\build_static.py --serve`, run in this folder with that Python, builds and serves this
section alone, in `practice/site/` (its "Job search" link has nothing to go to there). The first
build downloads the runtimes your code runs with in the browser, Pyodide (Python), ruff, javac with
TeaVM (Java) and clang (C++), plus Transformers.js and ONNX Runtime Web, which transcribe recorded
answers. They come from the npm registry at pinned versions; the build checks them against their
published hashes and keeps them in `practice/.cache/` for later builds, with the precompiled
headers (about half a minute to make). The local server only hands the files to the browser and
listens on 127.0.0.1. Any static file server would do, but opening `site/index.html` as a file
won't work: browsers don't run its modules and workers from a `file://` page.

A local copy keeps its own history, separate from the live site's (see
[Your history](#your-history)).

## Publishing (GitHub Pages)

`.github/workflows/pages.yml` publishes the site at https://engjobkit.com/ on every push to
`master`: it builds it with the root `build.py`, runs this section's and the Jobs section's test
suites and deploys `site/`. One-time setup, in Settings > Pages: set Source to GitHub Actions, set
Custom domain to `engjobkit.com` (with its DNS pointed at GitHub Pages; no `CNAME` file is needed)
and turn on Enforce HTTPS.

**Addresses.** Every problem, study page and list has its own address, such as
`https://engjobkit.com/practice/algorithms/coin-change/`. The build writes an HTML file there with
the page's text, title, description and link preview (`engjobkit/sitepages.py`), so search engines
and shared links work, and the app takes over once it loads. Hints and solutions have pages too,
which ask search engines not to index them. Inside the app and in the content, pages go by routes
such as `#/algo/problem/a05_coin_change`; `routes.js` and `urls.py` map one to the other. Old links
with those routes still work, also on the landing page (`https://engjobkit.com/#/algo`). Sessions
and reviews have only a route, since they exist only in your browser.

Everything the browser runs is in the site, so it gives the answers away to anyone who looks: every
problem's tests, hidden ones included, are in `tests/`, and the reference solutions, explanations
and reference designs are in `data/`. The app itself shows hidden tests only as pass counts, and
asks before opening a spoiler.

## Screenshots

The session screenshots use demo questions that aren't in the practice set ("Parking garage" for
coding, "Daily Temperatures" for algorithms, "Pastebin" for system design), so they don't spoil the
real ones.

**Home:** what to do next, then the kinds of practice.

![Home page with a card for each kind of practice](docs/screenshots/home.png)

**Coding problems:** start a problem or a random one, or open its question, hints or reference
solution without starting a session.

![Coding problem list](docs/screenshots/coding.png)

**Run:** shown tests list every call with the expected value, what you returned and your `print()`
output. Here the Level 3 code charges the rate at exit instead of the rate at entry.

![Session view with a failing shown test](docs/screenshots/session-run.png)

**Submit:** hidden tests run as well but report only counts. When everything passes, the next
level unlocks.

![Session view after a submit that unlocked Level 4](docs/screenshots/session-submit.png)

**Review:** the timed result next to the result including overtime, pacing against the targets,
then the analysis, hints, reference solution, your code and a timeline.

![Review page for a finished session](docs/screenshots/review.png)

**History:** what to do next, what's due for another try, your strengths by pattern, and every
attempt.

![History page](docs/screenshots/history.png)

**Algorithms:** the foundations pages, then the problems, filtered by difficulty, pattern or
status. Each card opens the question, hints or solution without starting a session.

![Algorithms page with the foundations pages and the problem list](docs/screenshots/algorithms.png)

**Algorithms session:** a correct brute force passes the examples, but a large hidden test runs
past its time limit, so the submit stops there.

![Algorithms session after a submit with a hidden test that is too slow](docs/screenshots/algo-session.png)

**Algorithms review:** the timed result, links to the foundations sections to study next, then the
explanation with diagrams and the commented solution, hints, your code and a timeline.

![Algorithms review on the explanation tab](docs/screenshots/algo-review.png)

**Foundations page:** sections and subsections on the left; every section can be linked to.
Diagrams like this hash ring are drawn from a few lines of markdown.

![System design foundations page on consistent hashing](docs/screenshots/foundations.png)

**System design session:** the question and the interviewer on the left, the whiteboard on the
right. Here you're 21 minutes in, drawing the diagram, with two hints asked so far.

![System design session with the whiteboard and the AI interviewer](docs/screenshots/design-session.png)

**System design review:** time used, score, hints and pauses, then tabs for the self-review, your
board, the interviewer's hints, your recording and the reference design.

![System design review with the self-review score](docs/screenshots/design-review.png)

**Tech investigation:** the React page, at the section on queries. Each file of the project is
shown under its path, with the explanation around it.

![Tech investigation page showing the queries.ts file of the React project](docs/screenshots/tech.png)

**Tech file browser:** the finished React project as a folder tree, with `swapi.ts` open and a
link to the section of the guide that explains it.

![File browser showing the React project's folder tree and the swapi.ts file with line numbers](docs/screenshots/tech-files.png)

## How a coding session works

- **Pick a problem** or a random one. You can prefer problems you haven't tried yet. Then choose the timer mode:
  - **Strict:** 90 minutes, no pausing. The clock is wall time saved with the session, so closing
    the tab doesn't stop it.
  - **Pausable:** pausing blurs the problem and your code and makes the editor read-only.
    Every pause is recorded in your history.
- **Pick a language:** Python, Java or C++ (the page remembers it). Each gets its own starter
  code, stubs, tests view, scratch file and reference solution. The hints and the solution
  analysis stay in Python.
- **Levels are revealed one at a time.** Level N+1 unlocks when *every* shown and hidden test for
  levels 1..N passes, so a regression in an earlier level blocks the unlock.
- **Run** (`Ctrl+Enter`) runs the shown tests with full detail: each call, the expected value,
  what you returned, your `print()` output and the traceback.
- **Submit** (`Ctrl+Shift+Enter`) also runs the hidden tests. Hidden results are counts only, per level.
- **Lint and format** use [ruff](https://docs.astral.sh/ruff/). Lint runs as you type and on every run,
  with markers in the editor and a Lint tab. It never blocks a level. **Format** (`Shift+Alt+F`)
  reformats your code. The rules are in `engjobkit/user_ruff.toml`. In Java and C++ the Lint tab
  shows the compiler's warnings instead, and there is no Format.
- **tests.py** is a read-only editor tab with the shown tests of every level you've unlocked, written
  as plain Python (`assert obj.method(...) == expected`). **Run** executes exactly these, and it
  grows when a level unlocks. Hidden tests aren't listed there; **Submit** runs them and reports
  counts only. In Java and C++ it's `Tests.java` or `tests.cpp`, written as `assertEquals(...)`
  or `EXPECT_EQ(...)` calls.
- **scratch.py** is another editor tab for quick experiments (`from solution import *`). It starts
  with an example test case, the first shown test of Level 1, plus a small `check(got, expected)`
  helper. Copy it to try your own calls, then press **Run scratch**. In Java and C++ it's
  `Scratch.java` or `scratch.cpp`: a `main` that calls your class and prints with `show(...)`.
- **At 0:00** your timed score is locked in. You can keep going untimed; anything finished after
  that is marked as overtime.
- **End session** opens the review: timed and overtime results, time to each level against the
  pacing targets (L1 15 min, L2 35, L3 60, L4 85), pauses, a run/submit timeline, design
  hints, solution analysis, the reference solution, your final code and the full problem.

Each problem card on the coding page also has **Question**, **Hints** and **Reference solution**
buttons. They open the full problem, the design hints or the reference solution without starting a
session. On a problem you haven't attempted they ask you to confirm first, and they stay locked
while a session on that problem is running.

Your code runs in your browser, in Pyodide (CPython 3.14 compiled to WebAssembly), with a fresh
interpreter in its own Web Worker for every run, so nothing one run does carries over to the next.
A run is stopped at 10 s, so an infinite loop can't hang the page, and it has only what the
browser allows a web page: no access to your files. Two things differ from Python on your
machine. There are no threads. And recursion that passes through built-in code is limited to a
few hundred levels: plain recursive calls are fine (the limit is 200,000 for algorithm problems),
and so are `functools.cache` and `max`, `min`, `sum`, `any`, `all` and `sorted` over a generator,
which the runner swaps for pure-Python versions in the browser. Recursion through others, such as
`list(...)` over a generator, stops Python, and the result says why.

Java and C++ are compiled in the browser too, to WebAssembly: Java with javac and TeaVM, C++
with clang (C++20, with `#include <bits/stdc++.h>`), in a Web Worker that stays loaded, so a
compile takes a second or two. Each run then gets a fresh worker, with the same 10 s stop. A
compile error is the run's result, with the line marked in the editor. The time limits are a
tenth of Python's: compiled code is that much faster, and a quadratic solution still fails them.
A few things differ from your machine:

- **Java:** a NullPointerException, an array index out of range or a stack overflow can't be
  caught: it ends the test with that error. Other exceptions behave as usual. The class library
  is TeaVM's, which has nearly everything interview code uses but not `StringJoiner`: use
  `String.join` or `Collectors.joining`.
- **C++:** exceptions are off, so `throw` doesn't compile, and a library call that would throw
  (`.at()` out of range, for example) ends the test with what it would have thrown. The standard
  library's debug checks are on, so `v[i]` out of range ends the test with a message instead of
  reading past the end. The library is LLVM's libc++, not GCC's: `<bits/stdc++.h>` works, and so
  do GCC's `__gcd` and `__lg`, but `pb_ds` doesn't, and `<regex>` needs its own `#include`. It's
  C++20, so C++23 additions such as `std::print` aren't there.
- **Both:** recursion goes a few thousand calls deep at most (Python's goes much deeper here).
  Deeper than that, use a loop or an explicit stack.

Whatever ends a test, the next one starts in a fresh copy of the program.

## How an algorithms session works

- **Pick a problem** or a random one that matches the difficulty and pattern filters. You can
  prefer problems you haven't tried yet. Then choose strict or pausable and the language, as for
  coding. An algorithms session can run alongside a coding or design session; only one of each
  can be active.
- **The clock** is 20, 30 or 40 minutes by difficulty.
- **Run** (`Ctrl+Enter`) runs the examples from the statement with full detail: the input, the
  expected answer, what you returned and your `print()` output.
- **Submit** (`Ctrl+Shift+Enter`) also runs the hidden tests: edge cases first, then large inputs.
  Hidden results are counts only. A large input has a time limit, and the first one your code
  runs past stops the submit and is reported as too slow, so a correct but slow answer doesn't pass.
- **Solved** means one submit passed every test. The first time that happens is recorded; after
  0:00 it counts as overtime. You can keep tidying your code afterwards.
- **scratch.py** starts with a call on the first example. For linked lists, trees and graphs it
  imports helpers that build them from plain lists and print them back. **Run scratch** runs it.
  `Scratch.java` and `scratch.cpp` do the same, with `makeList`, `makeTree` and `makeGraph`.
- **Lint and format** work as for coding, except that camelCase method names are allowed, because
  the problems use them. The rules are in `engjobkit/user_ruff_algo.toml`.
- **In Java and C++** the statement shows the method's signature in that language, and lists,
  trees and graphs are the usual `ListNode`, `TreeNode` and `Node` classes. The explanation's code
  is in Python, with the solution in all three.
- **End session** opens the review: the timed result and the result including overtime, then
  tabs for the explanation (with the commented solution), hints, your code, the problem and a timeline of
  runs and submits. Links at the top lead to the foundations sections the problem builds on.

Each problem card also has **Question**, **Hints** and **Solution** buttons, and a problem's title
opens its overview page with your past attempts. Explanations and foundations pages link to
problems through that overview, so following a link offers a timed attempt before any spoilers.
As with coding, the study views ask you to confirm first on a problem you haven't attempted, and
they stay locked while a session on that problem is running.

## How a system design session works

- **Pick a question** or a random one, then the timer mode. Strict and pausable work as for coding,
  with a 45-minute clock. A design session can run alongside a coding session; only one of each
  can be active.
- **One clock, no steps.** The round isn't split up on screen. The framework guide's seven steps
  (READDDD: Requirements 5 min, Estimates 3, API 5, Data model 5, Diagram 10, Deep dives 15,
  Done 2) are the pace to aim for.
- **Whiteboard:** one board for the whole round, with six tools: text, box, circle, diamond, line
  and arrow. Double-click empty space to type, or add a shape and type inside it; Enter starts a
  new line, Esc finishes, and a `# ` line is a heading. **Line** and **Arrow** (or L and A) draw
  from one item to another, so they connect shapes and text; an end dropped on empty space stays
  where it is. Drag a selected line's end dot to reconnect it. A line can be switched to one-way,
  two-way or plain, dashed, and labeled. Anything placed entirely inside a shape moves with it,
  and double-clicking inside a big box away from its label adds text there. Undo, copy and paste,
  zoom and Fit work as usual. The board saves every few seconds.
- **No spoilers while you work.** The hints, key points and reference design stay hidden until
  the session ends.
- **At 0:00** you can keep going; the extra time shows as overtime.
- **End session** opens the review: time used, score, hints and pauses, then tabs for the
  self-review, your board, the interviewer's hints, the recording and the reference design. The
  self-review has the question's key points and the framework checklist (ten items). Your ticks
  save as you go and become the score shown in history. The reference design tab starts with the
  hints and the foundations sections to review, grouped by page.

Each question card also has **Hints** and **Reference design** buttons. As with coding, they ask
you to confirm first on a question you haven't attempted, and they stay locked while a session on
that question is running.

## How a behavioral session works

- **Pick a question**, or a round of four on different themes, then the timer mode. The clock is
  seven minutes a question for the whole round; **Next question** moves on when you're done.
- **Answer out loud or in writing.** Record keeps the sound and transcribes it as you speak. The
  answer box counts words and says how long they take to say. **Your stories** opens your story
  bank, the ones that fit the question's theme first.
- **The interviewer follows up** when you ask: **Probing** asks what a real one would ask next
  about the answer you gave.
- **End & review** shows what each question looks for, the key points to tick (your score), the
  usual mistakes and an example answer, next to what you wrote.

## The AI interviewer

Every kind of session has one, with three profiles:

- **Strict** answers yes or no and little else.
- **Helpful** answers in about three sentences of background or a follow-up nudge.
- **Probing** asks the follow-ups a real interviewer would and pushes back on your answers. With
  your own key it can also interrupt every few minutes, if you tick the box.

Ask a question, or leave it blank for a hint on where you are (for Probing, its next question).
Each request carries the question, the time used, your work (the board as text, your code or your
written answer), the conversation so far and, if you record, a transcript of what you said. Every
exchange is logged with its time, shown on the review and counted in history.

There are two ways to run it:

- **With your own API key** for **Claude**, **Gemini** or **ChatGPT** (AI settings), the page asks
  that service's API directly: the Claude API, the Gemini API or the OpenAI API. Each service has
  its own key and model; pick a suggested model or type any model ID. Keys stay in this browser:
  for the tab only, or remembered if you tick the box. These requests also carry the interviewer's
  notes (key points and the reference design or solution) so its answers are grounded; it's told
  never to reveal them. Opening AI settings pauses a pausable session, which stays paused until
  you press Resume; a strict session's clock keeps running.
- **With no key**, **Copy prompt** puts the request on the clipboard, without the notes, for any
  AI agent. Paste its reply back to log it.

**Feedback.** On the review, the interviewer reads your work, the transcript and the conversation
against the reference and writes a verdict with scores, what you covered and what to work on. It's
saved with the session. It works both ways, with a key or by copy and paste.

**Record**, in every session, captures sound only, for listening back to how you explained things.
It pauses with the session and stops when the session ends. Recordings stay in this browser
(IndexedDB), are not part of the history export, and can be played, downloaded or deleted on the
review.

- Record first asks which speech model to use: **Small and fast** (Whisper tiny.en, 39M
  parameters, 44 MB, about twice as fast, mishears more words) or **Large and accurate**
  (Whisper base.en, 74M parameters, 80 MB, better with technical terms). Your last choice is
  preselected, and a model already in this browser says so. The model starts loading as soon
  as you pick it, with its progress beside Record. It downloads from Hugging Face the first
  time only: the browser keeps it (Cache Storage), so after that it loads with no network,
  offline too. While it records, the page transcribes it in the background with that Whisper
  model (Transformers.js), in this browser: the audio is never uploaded. The transcript, with
  session times, is saved with the recording, and every interviewer request carries it, so it
  goes to the AI service you use. A request waits a few seconds while the last stretch is
  transcribed; **Skip** sends it without the transcript.

## What to practice next

**History** is more than a list of attempts:

- **Do this next** picks one thing, and says why. The front page shows it too.
- **Due for another try** brings problems back: solve one in time and it returns after 7 days, then
  21, 60 and 120; miss it and it's back within the week.
- **Algorithms by pattern** shows how strong you are in each, weakest first. Recent attempts count
  for more.
- Practice by week, and where the clock beats you in the coding assessment.

**An interview plan** (Plan in the top bar) takes the interview's date, its rounds and how long you
have each day, and lays out what to do on each day until then, from the same reasoning. If you use
the [job tracker](../jobs/README.md) in the same browser, it offers the applications waiting on an
assessment or an interview. All of it is worked out in the browser (`coach.js`), without AI.

## Your history

Your attempts are saved in the browser's localStorage, separately for each browser and each site
address: the live site and a local copy keep separate histories. **Export history** on the
History page saves every track's attempts, your stories and your interview plans to a JSON file,
and **Import history** adds a file's to the browser's (ones it already has are skipped). That's how
to keep a backup or move to another browser. Clearing the site's data in the browser resets it.

Before the app moved into the browser, a local server kept history in `data/prac.db` (SQLite).
`tools/export_history.py` writes that to a file Import history accepts:

```
..\.venv\Scripts\python tools\export_history.py    # writes engJobKit-history-<date>.json
```

## Architecture

**While you practice.** The app is a set of static files, and everything runs in the browser tab:
the sessions, the clock, the scoring, your code and ruff.

![Architecture: the static files load into a browser tab, where backend.js keeps sessions in localStorage, lint.js runs ruff in WebAssembly, python.js runs each job in a fresh Web Worker with Pyodide, and compiled.js compiles Java and C++ in a worker that stays loaded and runs each build in a fresh one](docs/diagrams/architecture.svg)

- **There is no server.** The pages call `api()` (`common.js`), which lands in `backend.js`: it
  answers with the JSON the pages expect, and keeps the sessions, the clock, the level gating,
  the scoring and your history in localStorage. `data.json` is a small index of what the lists
  show; a problem's or a study page's text comes from `data/<track>/<id>.json` when you open it,
  and a problem's tests from `tests/<track>/<id>.json` the first time you run it.
- **Every public page is also a file.** `sitepages.py` writes an HTML page for each address, with
  the page's text and its title, description and link preview. `app.js` then takes over in place.
- **Code runs in a Web Worker.** `python.js` hands each Run, Submit or Run scratch to a fresh
  worker (`py-worker.js`, with Pyodide and `runner.py` loaded) and starts the next one ahead of
  time. The page enforces the limits by ending the worker: the whole run at 10 s, and a call with
  a time limit at 1.5 times that limit (the runner says when each such call starts). Tests that
  finished keep their results either way.
- **One runner, two homes.** `runner.py` runs in the browser and also natively, where the build
  tools check every reference solution through it in a subprocess (`execution.py`). In the
  browser it swaps the C code that recursive solutions recurse through for pure-Python versions,
  and keeps every test's linked lists and trees alive, because freeing a long one recurses in C
  past the small WebAssembly stack.
- **Java and C++ compile in a worker that stays loaded.** `compiled.js` gives each the same
  interface as `python.js`, and reuses a build while the code is unchanged. `lang-compile.js`
  holds the compiler (`compilers.js`: javac and TeaVM, or clang with the precompiled headers).
  `lang-run.js` runs each build in a fresh worker. The harness (`lang-job.js`) feeds the program the
  tests as JSON and gets back what each call returned. `judge.js` compares that with the expected
  answers and reports each test the way `runner.py` does, so the rest of the app treats every
  language alike. A problem with its own validator has it in both `checker.py` and `checker.js`.
- **The Java and C++ versions are generated.** The build reads the type annotations on each
  problem's Python signatures (`langs.py`). From them it writes each language's starter code,
  stubs, tests view and scratch file. It also writes the harness that decodes the test values
  into typed arguments; `static/lang/` holds the parts every problem shares.
- **Lint is ruff compiled to WebAssembly** (`lint.js`), with `user_ruff.toml` and
  `user_ruff_algo.toml` merged into `data.json` by the build.
- **Hidden tests show as counts.** `backend.js` returns full detail for shown tests and only pass
  counts per level for hidden ones. They aren't secret, though: they're in the site's files.
- **tests.py and the scratch example are generated, not stored.** `testsource.py` renders them
  from the shown entries in `tests.json` at build time, so every problem gets them and they can
  never drift from what Run executes. Only unlocked levels are shown, so nothing leaks from later
  levels.
- **The timer is wall clock minus recorded pauses**, saved with the session, so refreshing or
  closing the tab changes nothing.
- **Every track reuses the same clock.** `backend.js` keeps each track's sessions apart and runs
  the same timer, pause and finish code for all four. System design questions and the framework are
  plain files in `designs/`, read by `designs.py`; behavioral ones are in `behavioral/`, read by
  `behavioral.py`. `algorithms.py` reads `algorithms/<id>/`. Tests are stored as plain lists, and
  the runner gets each problem's options: adapters that build linked lists, trees and graphs before
  the call, an answer comparison that ignores order or calls the problem's own validator, and a
  per-test time limit that stops a submit at the first test that's too slow.
- **Study pages are markdown, rendered at build time.** Python-Markdown renders the foundations
  pages and the tech investigations (`pages.py`, which also builds their tables of contents and
  section links), the statements, explanations and reference designs into `data/`. A tech
  page's ```` ```include ```` blocks are replaced with the project files they name, and `tech.py`
  adds the whole project for the file browser. The browser colours Python, TypeScript, CSS, JSON,
  HTML and Markdown with Monaco's tokenizers, without loading an editor. `diagrams.py` draws the
  data-structure blocks (arrays, trees, linked lists, grids, intervals, hash rings) as SVG.
  Mermaid, bundled in `static/vendor/`, draws the flowcharts and sequence and state diagrams in
  the browser, and is only loaded on pages that have one.

**Building problems.** `tools/build_problem.py` turns the spoiler sources in `reference/` into
what the app serves from `problems/`, and checks the hidden tests along the way.
`tools/build_algo.py` does the same for an algorithm problem: it computes the expected answers
with the reference solution, checks them against a brute-force solution on every test and on
random inputs, and runs both the reference and the empty starter code through the real runner.

![Build pipeline: tools/build_problem.py turns reference/ sources into tests.json and stubs.json, and fails if any check fails](docs/diagrams/build.svg)

## Layout

```
engjobkit/static/    the app as the browser runs it: the pages, backend.js, python.js, lint.js,
                     compiled.js and the Java and C++ workers (Monaco and Mermaid are bundled)
engjobkit/static/lang/  the Java and C++ sources every problem's harness shares
engjobkit/           runner.py (runs the tests, in the browser and for the build tools), langs.py
                     (the Java and C++ versions of each problem), and the Python that renders the
                     content into the site
problems/<pid>/      what the app reads: statements, review pages, built tests.json and stubs.json
reference/<pid>/     SPOILERS: reference solution (Python, Java, C++), test source, random
                     generator, mutants
algorithms/<id>/     algorithm problems: problem.json, statement.md, test inputs (cases.py) and
                     the built tests.json; SPOILERS: hints.md, explanation.md, solution.py,
                     solution.java, solution.cpp
algorithms/foundations/  the algorithms foundations pages (markdown)
designs/<qid>/       system design questions: design.json (prompt, hints, key points) and
                     reference.md (SPOILER: the reference design)
designs/foundations/ the system design foundations pages (markdown)
designs/framework.*  the framework guide (the seven steps) and the self-review checklist; the
                     JSON's step titles only label old sessions' per-step notes
behavioral/          questions.json (the questions, with what a good answer covers and an example)
                     and guide.md
tech/NN_slug.md      a tech investigation's page (markdown, with ```include blocks)
tech/<slug>/         the project it walks through, named after the page's slug, e.g.
                     tech/react-swapi/ for 01_react_swapi.md (a Vite + React app; npm install
                     creates node_modules/ there, which its .gitignore excludes)
tools/               build_static.py (build the site; --serve serves it), build_problem.py
                     (compile and verify problems), dsl.py (test format parser), build_algo.py
                     (build and verify algorithm problems), check_content.py (check the study
                     content's diagrams, links and missing parts), check_solutions.mjs (run Java or
                     C++ solutions on the built site), export_history.py (old history to an import
                     file),
                     build_cpp_pch.mjs (precompiles the C++ headers for build_static.py)
tests/               the Python tests (unittest); tests/js/ the browser side, run in Node
docs/                README screenshots, architecture diagrams (SVG, edit them directly) and
                     writing-content.md (how to write study pages and diagrams)
```

The hidden tests are in `problems/<pid>/tests.json` and `algorithms/<id>/tests.json`, the
reference solutions are in `reference/<pid>/` and `algorithms/<id>/` (`solution.py`,
`solution.java` and `solution.cpp`), and the reference designs are in `designs/<qid>/reference.md`.
Don't open them before you've practiced.

## Developing

```
cd practice
..\.venv\Scripts\python -m unittest discover -s tests  # content, build, runner, every problem natively
..\.venv\Scripts\python ..\build.py                    # then the browser side, in Node 22 or newer:
node --test "tests/js/*.test.mjs"                       # backend, every problem in Pyodide, ruff, Java, C++
..\.venv\Scripts\python tools\build_problem.py --all    # rebuild and verify all problems
..\.venv\Scripts\python tools\build_algo.py --check     # verify every algorithm problem (no writes)
..\.venv\Scripts\python tools\check_content.py          # diagrams, links and missing parts in the content
..\.venv\Scripts\python -m ruff check . && ..\.venv\Scripts\python -m ruff format --check engjobkit tools tests algorithms designs
```

The Python tests import `engjobkit` from this folder, so run them from here. `ruff format` also
formats the Python code blocks in the study pages' markdown. The lint tests compare against native
ruff: if `ruff` isn't on your PATH, set `RUFF` to `..\.venv\Scripts\ruff.exe`.

The JavaScript tests run the built site (`../site/practice/`, else `site/`, or `$ENGJOBKIT_SITE`),
so build it first; they test what ships. They run
`backend.js` against the real `data.json` with fakes for Python and ruff, every reference solution
against every test in Pyodide within the time limits the page enforces, `python.js` through its
real worker script (a stand-in gives Node the browser's `Worker`), and ruff's WebAssembly build
against native ruff. `coach.test.mjs` checks what History and the plan suggest, and
`routes.test.mjs` that every address in the site leads to a page.

Java and C++ are tested with the site's own javac and clang:

- `sweep-java.test.mjs` and `sweep-cpp.test.mjs` take every problem. The reference solution must
  pass every test, hidden ones included, at the page's time limits, and the starter code must
  build without a warning and run at every level. That's over 200 builds a language, shared out
  over worker threads (half the machine's cores).
- `java.test.mjs` and `cpp.test.mjs` check that solutions fail as they should: a crash fails only
  its test, compile errors mark their line, and slow code is too slow.
- `languages.test.mjs` runs the standard library and language features interview code uses
  (collections, streams, records, ranges, `std::format` and more, in `tests/js/apis/`), and checks
  that `StringJoiner` and `throw` still don't compile, so the notes above stay true.

While you write a solution, run just that one:

```
node tools/check_solutions.mjs java a05_coin_change      # or cpp; no names for all of them
```

`build_problem.py` compiles `reference/<pid>/tests.txt` into `tests.json`. The build fails if any of these checks fail:
- hand-written expectations must match the reference solution
- every test may only call methods from its own level or earlier
- timestamps must increase within each test
- the reference must pass through the real runner
- every deliberately buggy **mutant** in `reference/<pid>/mutants/` must fail at least one hidden test

To add a problem, follow `reference/AUTHORING.md`.

To add an algorithm problem, follow [algorithms/README.md](algorithms/README.md): it covers the
folder layout, linked list, tree and graph arguments, answers in any order, and sizing the large
tests so that a slow solution fails.

To add a system design question, create `designs/<qid>/` with a `design.json` (copy an existing
one: `id` must match the folder name, `number` sets the order and `foundations` lists the
sections to review) and a `reference.md` with the reference design. `tests/test_designs.py`
checks that every question is complete.

To add a behavioral question, add it to `behavioral/questions.json` (copy an existing one; ids and
numbers go in order). `tools/check_content.py behavioral` reports missing parts.

To write or edit a foundations page, an explanation or a reference design, see
[docs/writing-content.md](docs/writing-content.md): the markdown, section links, Mermaid and the
data-structure diagram blocks. Then run `tools/check_content.py`.

To add a tech investigation, write the page as `tech/NN_slug.md` (`NN` sets the order, `slug`
becomes the route `#/tech/<slug>` and the address `/practice/tech/<slug>/`) and put the project,
with its own tests and README, in `tech/<slug>/`: a folder with the page's slug is what gives the
page its file browser. Show the project's files with ```` ```include ```` blocks (see
[docs/writing-content.md](docs/writing-content.md#tech-investigations)), then run
`tools/check_content.py tech`, which reports includes and links that don't resolve. The file
browser lists every file except what the project's `.gitignore` ignores, `node_modules/`, build
output and `.env` files; the static site publishes the rest. For the React project:

```
cd tech\react-swapi
npm run typecheck && npm run lint && npm test && npx prettier --check .
```

For the LLM project:

```
cd tech\llm-triage
uv run pytest && uv run ruff check
```

For the online mapping project (add `--extra deep` to include the PyTorch tests):

```
cd tech\online-mapping
uv run pytest && uv run ruff check
uv run --extra deep pytest
```

These environment variables point the build at other directories: `ENGJOBKIT_PROBLEMS` (problem
set), `ENGJOBKIT_REFERENCE` (reference solutions shown on the review page), `ENGJOBKIT_ALGO`
(algorithm problems and their foundations pages), `ENGJOBKIT_DESIGNS` (system design questions,
foundations pages and framework), `ENGJOBKIT_BEHAVIORAL` (behavioral questions and guide) and
`ENGJOBKIT_TECH` (tech investigations). The README screenshots were taken
with them set to throwaway demo sets.
