# Eng Job Kit

Live site: https://engjobkit.com/

Practice for software engineering interviews, and tools for the job search around them. Both run
in the browser, with no account and no server of their own, and what you save stays in your
browser. The live site counts visits with Cloudflare Web Analytics
([analytics.js](practice/engjobkit/static/analytics.js)), which sets no cookies and reports page
addresses without anything after `?` or `#`. Every problem and study page has an address of its
own, so the counts are per page; sessions, reviews and the tracker stay behind `#`. The
[privacy page](https://engjobkit.com/privacy.html) says what is sent where.

| Section | On the site | In the repo |
| --- | --- | --- |
| **Interview practice**: timed multi-level coding problems and algorithm problems in Python, Java or C++, system design and behavioral rounds with an AI interviewer that follows up and writes feedback, a history that says what to practice next, plans up to an interview date, foundations pages to study from and tech investigations | [/practice/](https://engjobkit.com/practice/) | [practice/](practice/README.md) |
| **Job search**: an application tracker that reads your job mail from Gmail, a shortlist for sorting the LinkedIn and Indeed postings a skill finds, and six AI skills (record your career for a reference folder, review your resume, find postings, fill in applications with drafted answers, find people to contact, research an interview loop), each copied whole into your AI agent with one button | [/jobs/](https://engjobkit.com/jobs/) | [jobs/](jobs/README.md) |

## Layout

```
serve.py      runs the site locally: sets up .venv, builds site/ and serves it
build.py      builds the whole site into site/ (gitignored), with sitemap.xml and robots.txt
home/         the landing page, the privacy page, the page for addresses that don't exist
              (404.html), their styles and pictures; og.html is the source of the link preview
              og.png and isn't published
practice/     the interview practice app (site/practice/)
jobs/         the job tracker page, its Python and the AI skills (site/jobs/)
.github/      the workflow that tests and publishes site/ to GitHub Pages on every push to master
```

## Build and run locally

Python 3.12 or newer, and Node 22 or newer (the build precompiles the C++ headers with it, and it
runs the browser tests):

```
python serve.py                # builds site/, opens http://127.0.0.1:8765/
python serve.py --no-build     # serves the last build again
```

The first run makes `.venv` and installs `practice/requirements.txt` there; the tests below use
it too.

The first build downloads Pyodide, ruff, javac with TeaVM, and clang (all WebAssembly) at
pinned, hash-checked versions and caches them in `practice/.cache/`. The Jobs section uses the
same Pyodide, from `site/practice/vendor/`.

## Tests

```
cd practice
..\.venv\Scripts\python -m unittest discover -s tests
node --test "tests/js/*.test.mjs"           # needs the built site; RUFF=..\.venv\Scripts\ruff.exe if ruff isn't on PATH
cd ..
.venv\Scripts\python -m unittest discover -s jobs\tests
node --test "jobs/tests/js/*.test.mjs"
```

Each section's README has the details.
