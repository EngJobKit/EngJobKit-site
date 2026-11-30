---
name: job-find
description: Search LinkedIn and Indeed in the user's own browser for recently posted jobs that match their profile (target roles and acceptable locations), save every posting as a file the Eng Job Kit Job finder imports, and summarize what's new. Use this whenever the user runs /job-find, or asks to find jobs, search LinkedIn or Indeed, see recent or new postings, or check what's been posted this week, including with their own keywords, places or date range.
---

# Job find

Searches LinkedIn and Indeed for jobs posted recently, reading only the search results pages, and saves what it reads to a file in `postings-raw/` in the **job-search folder**: `$JOB_SEARCH_DIR` if set, otherwise the current directory if it has `job-paths.json`, `profile.schema.json` or `reference/profile.yaml`, otherwise `~/job-search`. The site's **Jobs > Job finder** page imports that file, cleans and de-duplicates the postings and charts them.

This skill only looks. It never applies, saves a job, sets an alert or messages anyone: those are the user's actions, under their name. To apply to something it finds, the user hands the link to the `job-apply` skill.

## 1. Plan the searches

Read the user's profile: the file `profile` names in `job-paths.json` in the job-search folder, otherwise `reference/profile.yaml` there. If it's missing, use the keywords and places in the user's request, asking for whichever they didn't give.

- **Keywords:** 1 to 3 short phrases built from `preferences.target_roles`, the way a job board matches them: 2 to 4 words, no "or" and no slashes. "Senior or staff backend / infrastructure software engineer" becomes `senior backend engineer` and `senior infrastructure engineer`. Leave out seniority words if the target roles don't name a level.
- **Places:** one search per entry in `location.acceptable_locations`. An area ("Denver area, onsite or hybrid (Denver, Boulder, ...)") searches its main city with the state, `Denver, CO`; the job board's own radius covers the suburbs. A remote entry ("Remote within the US") is a remote search with the location `United States`.
- **Posted within:** 1 day unless the user says otherwise; use 1, 3, 7 or 14.
- **Sources:** both LinkedIn and Indeed unless the user names one.

Anything the user asks for (keywords, places, days, sources) replaces what the profile suggests. Each keyword and place pair is one search per source. Keep to **at most 6 results-page loads per source** in a run, counting second pages; if the plan needs more, run the first 6 and list the rest for next time.

Build each search's URL exactly like this, so the filters are right. Percent-encode the keywords and the place (a space is `%20`, a comma `%2C`):

| Source | URL |
|---|---|
| LinkedIn | `https://www.linkedin.com/jobs/search/?keywords=<keywords>&location=<place>&f_TPR=r<seconds>&sortBy=DD` |
| Indeed | `https://www.indeed.com/jobs?q=<keywords>&l=<place>&fromage=<days>&sort=date` |

- `<seconds>` is the days in seconds: `86400`, `259200`, `604800` or `1209600` for 1, 3, 7 or 14 days.
- **Remote search:** on LinkedIn add `&f_WT=2`; on Indeed make the place `Remote`.
- **No place:** on LinkedIn leave out `location`; on Indeed leave `l` empty.
- **Second page:** add `&start=25` on LinkedIn, `&start=10` on Indeed.

## 2. Read each results page

Use your browser tools on the user's own signed-in Chrome: open a URL, read the page text, read its links, and run JavaScript in the page if your tools can. Work in one new tab and leave the user's other tabs alone.

Open the search URL and wait for the results to load. On LinkedIn, the list loads as it scrolls: scroll the results list to the bottom two or three times, a second apart, before collecting. Then collect the cards. Try JavaScript first:

**LinkedIn** (signed in or not):

```js
(() => {
  const seen = new Map();
  for (const a of document.querySelectorAll('a[href*="/jobs/view/"]')) {
    const m = a.href.match(/\/jobs\/view\/(?:[^/?#]*-)?(\d+)(?=[/?#]|$)/);
    if (!m || seen.has(m[1])) continue;
    const card = a.closest('li') || a.parentElement;
    seen.set(m[1], { id: m[1], url: a.href,
      lines: (card.innerText || '').split('\n').map(s => s.trim()).filter(Boolean) });
  }
  return JSON.stringify([...seen.values()]);
})()
```

**Indeed:**

```js
(() => {
  const seen = new Map();
  for (const el of document.querySelectorAll('[data-jk]')) {
    const id = el.getAttribute('data-jk');
    if (!id || seen.has(id)) continue;
    const card = el.closest('.job_seen_beacon, .cardOutline, li') || el;
    seen.set(id, { id, lines: (card.innerText || '').split('\n').map(s => s.trim()).filter(Boolean) });
  }
  return JSON.stringify([...seen.values()]);
})()
```

If you can't run JavaScript, or it returns nothing, read the page's links and text instead: LinkedIn job links contain `/jobs/view/<id>`, Indeed's contain `jk=<id>`, and each card's text sits around its link.

Turn each card's lines into one posting, taking text **as shown**:

| Field | From the card |
|---|---|
| `id` | the number from `/jobs/view/<id>` (LinkedIn) or the `jk` value (Indeed) |
| `url` | the job link if you have it; Job finder rebuilds a clean one from the id anyway |
| `title` | the job title (LinkedIn often repeats it on the next line; take it once) |
| `company` | the company name |
| `location` | the place line, with any "(Remote)", "(Hybrid)", "Hybrid work in ..." left in; Job finder reads the workplace from it |
| `posted_text` | "2 days ago", "Just posted", "30+ days ago", "Posted 3 days ago"; empty if the card shows no date |
| `salary_text` | the pay line ("$150K/yr - $190K/yr", "$60 - $75 an hour"), or empty |
| `easy_apply` | `true` if the card says "Easy Apply" (LinkedIn) or "Easily apply" (Indeed), otherwise `null` |

Leave out ads for courses or services, and "jobs you may be interested in" blocks that aren't results of this search.

Take a second page only when the first page was full (25 on LinkedIn, 10 or more on Indeed) and the run is still under its page-load budget.

**Pace:** wait 10 to 20 seconds between LinkedIn page loads, and a few seconds between Indeed loads. Don't open individual job postings: the results pages have everything above.

**Stop a source** when it shows a CAPTCHA, a "verify you're human" check, an unusual-activity warning or a sign-in wall. Don't try to get around it: skip that source's remaining searches, carry on with the other source, and tell the user what you saw so they can deal with it in their browser.

## 3. Save

Each run writes one file, `postings-raw/<YYYY-MM-DD-HHMM>.json` in the job-search folder (create the folder if needed): a JSON list with one entry per search. Write it again after each search, so a run that stops early keeps what it read.

```json
[
  {
    "source": "linkedin",
    "query": "senior backend engineer",
    "location": "Denver, CO",
    "remote": false,
    "days": 1,
    "url": "<the search URL>",
    "ran_at": "2026-11-27T15:04:05Z",
    "note": "",
    "postings": [
      {"id": "4012345678", "url": "https://www.linkedin.com/jobs/view/4012345678/", "title": "Senior Backend Engineer",
       "company": "Northwind", "location": "Denver, CO (Hybrid)", "posted_text": "2 days ago",
       "salary_text": "$150K/yr - $190K/yr", "easy_apply": true}
    ]
  }
]
```

`source` is `linkedin` or `indeed`. `ran_at` is the time you read the page, in UTC; posting dates are worked out from it. Put anything odd in `note` ("stopped: verification check", "only 3 results"). A search that found nothing still gets an entry with an empty `postings` list, so the site shows it ran. Keep dates and pay as the cards word them: Job finder converts them, and merges the same job seen twice. Before reporting, check that the file reads as valid JSON.

## 4. Report

Tell the user, briefly:

- the searches run (and any skipped or stopped, with why);
- how many postings you read, and how many of them aren't in an earlier file in `postings-raw/` (compare ids);
- the companies with the most of those new postings, and any posting that lists pay;
- the five newest that best match the target roles, each with its link (`https://www.linkedin.com/jobs/view/<id>/` or `https://www.indeed.com/viewjob?jk=<id>`).

Finish with where to see it all: on the site's **Jobs > Job finder** page (`https://engjobkit.com/jobs/#/finder`, or the same page on a local build), choose **Import postings** and pick this run's file. The page adds it to earlier imports without duplicates, charts postings by day, source, company, workplace and pay, and keeps the data in that browser only.

## Ground rules

- Read only. Never click Apply, Easy Apply, Save, "Set alert", Follow or Message, and never fill in anything on LinkedIn or Indeed.
- Keep browsing light: results pages only, at most 6 page loads per source per run, 10 to 20 seconds apart on LinkedIn. The user needs these accounts for their job search.
- Stop a source at the first CAPTCHA, verification check or sign-in wall, and tell the user. Don't retry it in a loop or work around it.
- Search with keywords and places only. Nothing else from the profile goes into a search or a URL.
- Record what the cards show. Don't guess a company, date or pay that isn't there.
