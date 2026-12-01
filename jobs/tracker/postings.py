"""
postings.py - the job postings the Find open positions skill reads, for the Job finder page.

The skill reads LinkedIn and Indeed search results in the browser and saves what the cards show, as
text, with how well each fits your resume. The page runs this in its Python (Pyodide) when you import
that file: it turns the cards into clean records (dates, pay, workplace, plain links) and merges them
without duplicates.

One search, as the skill saves it (a run's file is a list of these):
  {"source": "linkedin", "query": "backend engineer", "location": "Denver, CO", "remote": false,
   "days": 1, "url": "<search url>", "ran_at": "2026-11-27T15:04:05Z", "note": "",
   "postings": [{"id": "4012345678", "url": "...", "title": "...", "company": "...",
                 "location": "Denver, CO (Hybrid)", "posted_text": "2 days ago",
                 "salary_text": "$150K/yr - $190K/yr", "easy_apply": true, "fit": "strong"}]}
"""

from __future__ import annotations

import datetime as dt
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

VERSION = 1
SOURCES = ("linkedin", "indeed")
MAX_SEARCHES = 200
POSTING_KEYS = (
    "id", "source", "url", "title", "company", "location", "workplace", "posted", "posted_text",
    "salary_text", "salary_min", "salary_max", "easy_apply", "fit", "query", "first_seen", "last_seen", "also_on",
)
FITS = ("strong", "good", "weak")  # how well a posting fits the resume, as the skill grades it
SEARCH_KEYS = ("source", "query", "location", "remote", "days", "url", "ran_at", "found", "note")
# Query parameters that only record where a click came from.
TRACKING_PARAMS = {"trk", "trackingid", "refid", "ref", "referrer", "src", "source", "from", "tk", "vjs", "eid"}


def now_iso() -> str:
    return dt.datetime.now(dt.UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


# ---------------------------------------------------------------- cleaning one posting

def clean(text) -> str:
    return " ".join(str(text or "").split())


def parse_date(value: str) -> dt.date:
    """The calendar date of an ISO timestamp ("2026-11-27T15:04:05Z") or date."""
    value = clean(value)
    if not value:
        return dt.datetime.now(dt.UTC).date()
    try:
        return dt.datetime.fromisoformat(value).date()  # 3.11+ reads a trailing Z
    except ValueError:
        return dt.date.fromisoformat(value[:10])


_AGO = re.compile(r"(\d+)\s*\+?\s*(minute|min|hour|hr|day|week|wk|month|mo)s?\b", re.IGNORECASE)
_TODAY = re.compile(r"\b(just posted|today|just now|new)\b", re.IGNORECASE)


def parse_posted(text: str, on: dt.date) -> str:
    """posted_text as shown on the card ("2 days ago", "Just posted", "30+ days ago") -> YYYY-MM-DD."""
    text = clean(text)
    if not text:
        return ""
    m = _AGO.search(text)
    if m:
        n, unit = int(m.group(1)), m.group(2).lower()
        days = 0 if unit in ("minute", "min", "hour", "hr") else n * {"day": 1, "week": 7, "wk": 7}.get(unit, 30)
        return (on - dt.timedelta(days=days)).isoformat()
    if re.search(r"\byesterday\b", text, re.IGNORECASE):
        return (on - dt.timedelta(days=1)).isoformat()
    if _TODAY.search(text):
        return on.isoformat()
    return ""


_PERIODS = (
    (re.compile(r"\b(hour|hourly|hr)\b|/\s*h\b", re.IGNORECASE), 2080),
    (re.compile(r"\b(day|daily)\b|/\s*d\b", re.IGNORECASE), 260),
    (re.compile(r"\b(week|weekly|wk)\b", re.IGNORECASE), 52),
    (re.compile(r"\b(month|monthly|mo)\b", re.IGNORECASE), 12),
    (re.compile(r"\b(year|yearly|annual|annually|yr)\b", re.IGNORECASE), 1),
)
_AMOUNT = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s*([kKmM])?(?![\w])")


def parse_salary(text: str) -> tuple[int | None, int | None]:
    """Pay as shown -> (min, max) in US dollars a year, or (None, None) if it isn't clearly USD."""
    text = clean(text)
    if "$" not in text or re.search(r"(?<![A-Za-z])(?!US\$)[A-Za-z]{1,3}\$|[€£¥₹]", text):
        return None, None
    amounts = []
    for m in _AMOUNT.finditer(text[text.index("$"):]):
        value = float(m.group(1).replace(",", ""))
        suffix = (m.group(2) or "").lower()
        value *= 1000 if suffix == "k" else 1_000_000 if suffix == "m" else 1
        amounts.append(value)
        if len(amounts) == 2:
            break
    if not amounts:
        return None, None
    per = next((mult for rx, mult in _PERIODS if rx.search(text)), None)
    if per is None:
        per = 2080 if max(amounts) < 500 else 1  # "$45 - $60" with no period is an hourly rate
    low, high = min(amounts) * per, max(amounts) * per
    if high < 15_000 or high > 5_000_000:  # not a plausible yearly pay
        return None, None
    return round(low), round(high)


_WORKPLACE = (
    (re.compile(r"\(\s*remote\s*\)", re.IGNORECASE), "remote"),
    (re.compile(r"\(\s*hybrid\s*\)", re.IGNORECASE), "hybrid"),
    (re.compile(r"\(\s*on[- ]?site\s*\)", re.IGNORECASE), "onsite"),
)


def parse_workplace(location: str, title: str = "") -> tuple[str, str]:
    """Location as shown -> (workplace, location without the workplace marker)."""
    loc = clean(location)
    for rx, kind in _WORKPLACE:
        if rx.search(loc):
            return kind, clean(rx.sub("", loc)).strip(" ,·-")
    m = re.match(r"^(hybrid(?: work| remote)?|remote|on[- ]?site)\s+in\s+(.+)$", loc, re.IGNORECASE)
    if m:
        word = m.group(1).lower()
        return ("hybrid" if word.startswith("hybrid") else "remote" if word == "remote" else "onsite"), clean(m.group(2))
    if re.fullmatch(r"(fully\s+)?remote", loc, re.IGNORECASE):
        return "remote", ""
    if re.fullmatch(r"hybrid( remote)?", loc, re.IGNORECASE):
        return "hybrid", ""
    if re.search(r"\bremote\b", loc, re.IGNORECASE):
        return "remote", clean(re.sub(r"\bremote\b", "", loc, flags=re.IGNORECASE)).strip(" ,·-()")
    if re.search(r"\bhybrid\b", loc, re.IGNORECASE):
        return "hybrid", clean(re.sub(r"\bhybrid\b", "", loc, flags=re.IGNORECASE)).strip(" ,·-()")
    t = clean(title)
    if re.search(r"\bhybrid\b", t, re.IGNORECASE):
        return "hybrid", loc
    if re.search(r"\bremote\b", t, re.IGNORECASE):
        return "remote", loc
    return "", loc


def source_id(source: str, raw_id: str, url: str) -> str:
    """The job's id on its source, from the id given or, failing that, the URL."""
    raw = clean(raw_id)
    if raw and ":" in raw and raw.split(":", 1)[0] in SOURCES:
        raw = raw.split(":", 1)[1]
    if raw:
        return raw
    url = clean(url)
    if source == "linkedin":
        m = (re.search(r"/jobs/view/(?:[^/?#]*-)?(\d+)(?=[/?#]|$)", url)
             or re.search(r"[?&]currentJobId=(\d+)", url) or re.search(r"jobPosting:(\d+)", url))
    else:
        m = re.search(r"[?&]jk=([0-9a-fA-F]+)", url)
    return m.group(1) if m else ""


def canonical_url(source: str, sid: str, url: str) -> str:
    """LinkedIn and Indeed links become their plain job page; other https links lose tracking params."""
    url = clean(url)
    host = urlsplit(url).hostname or "" if url else ""
    on_source = host == f"{source}.com" or host.endswith(f".{source}.com")
    if not url or on_source:
        if not sid:
            return ""
        return (f"https://www.linkedin.com/jobs/view/{sid}/" if source == "linkedin"
                else f"https://www.indeed.com/viewjob?jk={sid}")
    parts = urlsplit(url)
    if parts.scheme != "https":
        return canonical_url(source, sid, "")
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
             if k.lower() not in TRACKING_PARAMS and not k.lower().startswith("utm_")]
    return urlunsplit(("https", parts.netloc, parts.path, urlencode(query), ""))


def normalize(source: str, raw: dict, on: dt.date, query: str) -> dict | None:
    """One card as the agent read it -> a postings.json record, or None if it has no id or title."""
    sid = source_id(source, raw.get("id", ""), raw.get("url", ""))
    title = clean(raw.get("title"))
    if not sid or not title:
        return None
    workplace, location = parse_workplace(raw.get("location", ""), title)
    salary_text = clean(raw.get("salary_text"))
    low, high = parse_salary(salary_text)
    posted_text = clean(raw.get("posted_text"))
    easy = raw.get("easy_apply")
    fit = clean(raw.get("fit")).lower()
    return {
        "id": f"{source}:{sid}",
        "source": source,
        "url": canonical_url(source, sid, raw.get("url", "")),
        "title": title,
        "company": clean(raw.get("company")),
        "location": location,
        "workplace": workplace,
        "posted": parse_posted(posted_text, on),
        "posted_text": posted_text,
        "salary_text": salary_text,
        "salary_min": low,
        "salary_max": high,
        "easy_apply": True if easy is True or str(easy).lower() in ("true", "yes", "1") else None,
        "fit": fit if fit in FITS else "",
        "query": clean(raw.get("query")) or query,
        "first_seen": on.isoformat(),
        "last_seen": on.isoformat(),
        "also_on": [],
    }


# ---------------------------------------------------------------- matching and merging

_SUFFIXES = {"inc", "llc", "ltd", "corp", "corporation", "co", "company", "plc", "gmbh", "lp", "llp", "limited", "incorporated"}
_WORDS = {"sr": "senior", "jr": "junior", "eng": "engineer", "swe": "software engineer", "mgr": "manager"}


def _words(text: str) -> list[str]:
    return re.sub(r"[^\w\s]", " ", clean(text).casefold().replace("&", " and ")).split()


def norm_company(name: str) -> str:
    words = _words(name)
    while words and words[-1] in _SUFFIXES:
        words.pop()
    return " ".join(words)


def norm_title(title: str) -> str:
    return " ".join(_WORDS.get(w, w) for w in _words(title))


def match_key(p: dict) -> tuple[str, str, str]:
    place = "remote" if p.get("workplace") == "remote" else " ".join(_words(p.get("location", "")))
    return norm_company(p.get("company", "")), norm_title(p.get("title", "")), place


def empty() -> dict:
    return {"version": VERSION, "updated_at": "", "searches": [], "postings": []}


def _fill(existing: dict, new: dict) -> None:
    """Keep what's known; take anything the existing record is missing."""
    for k in ("url", "title", "company", "location", "workplace", "posted", "posted_text", "salary_text", "query"):
        if not existing.get(k) and new.get(k):
            existing[k] = new[k]
    if existing.get("salary_min") is None and new.get("salary_min") is not None:
        existing["salary_min"], existing["salary_max"] = new["salary_min"], new["salary_max"]
    if not existing.get("easy_apply") and new.get("easy_apply"):
        existing["easy_apply"] = True
    # Unlike the card's facts, fit is a judgement (the resume may have changed): the latest one stands.
    if new["fit"] and (not existing.get("fit") or new["last_seen"] >= (existing.get("last_seen") or "")):
        existing["fit"] = new["fit"]
    existing["last_seen"] = max(existing.get("last_seen") or "", new["last_seen"])
    existing["first_seen"] = min(existing.get("first_seen") or new["first_seen"], new["first_seen"])


def sort_postings(postings: list[dict]) -> list[dict]:
    postings.sort(key=lambda p: (p.get("posted") or "", p.get("first_seen") or "", p["id"]), reverse=True)
    return postings


def add_batch(data: dict, batch: dict) -> dict:
    """Merge one search's results into `data`. Returns counts: found, new, seen, also_on, skipped.
    Adding the same search again changes nothing."""
    source = clean(batch.get("source")).lower()
    if source not in SOURCES:
        raise ValueError(f"batch source must be one of {', '.join(SOURCES)}, not {batch.get('source')!r}")
    ran_at = clean(batch.get("ran_at")) or now_iso()
    try:
        on = parse_date(ran_at)
    except ValueError:
        raise ValueError(f"A search's ran_at isn't a date: {ran_at!r}.") from None
    query = clean(batch.get("query"))
    by_id: dict[str, dict] = {}
    by_key: dict[tuple, dict] = {}
    for p in data["postings"]:
        for pid in (p["id"], *p.get("also_on", [])):
            by_id[pid] = p
        by_key.setdefault(match_key(p), p)
    counts = {"found": 0, "new": 0, "seen": 0, "also_on": 0, "skipped": 0}
    for raw in batch.get("postings") or []:
        counts["found"] += 1
        rec = normalize(source, raw if isinstance(raw, dict) else {}, on, query)
        if rec is None:
            counts["skipped"] += 1
            continue
        same = by_id.get(rec["id"])
        if same is not None:
            _fill(same, rec)
            counts["seen"] += 1
            continue
        twin = by_key.get(match_key(rec))
        if twin is not None and twin["source"] != source and rec["company"]:
            twin.setdefault("also_on", []).append(rec["id"])
            _fill(twin, rec)
            by_id[rec["id"]] = twin
            counts["also_on"] += 1
            continue
        data["postings"].append(rec)
        by_id[rec["id"]] = rec
        by_key.setdefault(match_key(rec), rec)
        counts["new"] += 1
    search_link = clean(batch.get("url"))
    days = clean(batch.get("days"))
    search = {
        "source": source, "query": query, "location": clean(batch.get("location")),
        "remote": bool(batch.get("remote")), "days": int(days) if days.isdecimal() else 0,
        "url": search_link if search_link.startswith("https://") else "",
        "ran_at": ran_at, "found": counts["found"], "note": clean(batch.get("note")),
    }
    same_run = ("source", "query", "location", "remote", "ran_at")
    data["searches"] = [search] + [s for s in data["searches"] if any(s.get(k) != search[k] for k in same_run)]
    data["searches"].sort(key=lambda s: s.get("ran_at") or "", reverse=True)
    del data["searches"][MAX_SEARCHES:]
    sort_postings(data["postings"])
    data["version"] = VERSION
    data["updated_at"] = max(data.get("updated_at") or "", ran_at)  # when the latest search ran
    return counts


def add_searches(data: dict, batches: list) -> dict:
    """Merge several searches' results into `data`, oldest first. Returns the counts added up."""
    if not all(isinstance(b, dict) for b in batches):
        raise ValueError("each search must be an object")
    totals = dict.fromkeys(("found", "new", "seen", "also_on", "skipped"), 0)
    for batch in sorted(batches, key=lambda b: clean(b.get("ran_at"))):
        for key, n in add_batch(data, batch).items():
            totals[key] += n
    return totals
