"""The HTML page at every public address of the practice section (urls.py): the lists, each
problem, its hints and solution, and the study pages.

Each page is the app's shell (static/index.html) with that page's text already in it, plus its
title, description and link preview, so search engines, link previews and readers without
JavaScript get the content, and it shows before the app loads. The app then draws the same page
over it, with your attempts and the Start button. The markup here mirrors what app.js, algo.js,
design.js, behavioral.js and learn.js draw, without anything that needs your browser's data.
"""

from __future__ import annotations

import html
import json
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote, urljoin

from . import algorithms, behavioral, config, designs, pages, problems, tech, urls

SITE_NAME = "Eng Job Kit"
LANGUAGES = "Python, Java and C++"
HOME = ("Interview practice", "#/")

# The shell's two slots.
_TITLE_SLOT = f"<title>{SITE_NAME}</title>"
_APP_SLOT = '<div class="loading">Loading…</div>'


@dataclass(frozen=True)
class SitePage:
    route: str  # "#/algo/problem/a05_coin_change": its address is urls.public_path(route)
    title: str
    description: str
    body: str  # what goes inside <main>, linking to other pages by route
    nav: str = ""  # the section highlighted in the top nav, by route
    trail: tuple[tuple[str, str], ...] = (HOME,)  # the pages above it: (name, route)
    lesson: bool = False  # study material: a problem, a solution or a study page
    listed: bool = True  # search engines may list it
    main_class: str = "page"


def write(out: Path, data: dict[str, dict], url: str) -> list[str]:
    """Write every page under `out`, published at `url`. `data` is build_static.data_files().
    Returns the addresses of the pages search engines should list."""
    shell = (config.STATIC_DIR / "index.html").read_text(encoding="utf-8")
    for slot in (_TITLE_SLOT, _APP_SLOT):
        if shell.count(slot) != 1:
            raise ValueError(f"static/index.html must have one {slot}")
    modules = _static_imports("app.js")
    listed = []
    for page in all_pages(data):
        path = urls.public_path(page.route)
        target = out / path / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(_document(shell, page, path, url, modules), encoding="utf-8")
        if page.listed:
            listed.append(path)
    return listed


# -- the document ------------------------------------------------------------------------
def _static_imports(name: str) -> list[str]:
    """The modules `name` imports, directly or not, so the page can fetch them all at once."""
    seen, queue = [], [name]
    while queue:
        module = queue.pop(0)
        if module in seen:
            continue
        seen.append(module)
        source = (config.STATIC_DIR / module).read_text(encoding="utf-8")
        found = re.findall(
            r'^(?:import|export|\}) ?(?:.*? )?from "\./([\w.-]+\.js)";', source, re.M
        )
        queue += found
    return seen


def _document(shell: str, page: SitePage, path: str, url: str, modules: list[str]) -> str:
    root = "../" * path.count("/")
    # The shell's own files, from wherever this page is.
    text = re.sub(r'\b(src|href)="(?![a-z]+:|#|/)([^"]*)"', rf'\1="{root}\2"', shell)
    text = text.replace(_TITLE_SLOT, _head(page, path, url, root, modules))
    body = f'{_topnav(page.nav)}<main class="{page.main_class}">{page.body}</main>'
    return text.replace(_APP_SLOT, urls.real_links(body, root))


def _head(page: SitePage, path: str, url: str, root: str, modules: list[str]) -> str:
    title = page.title if SITE_NAME in page.title else f"{page.title} · {SITE_NAME}"
    here = urljoin(url, path)
    image = urljoin(url, "../og.png")
    meta = [
        f"<title>{_esc(title)}</title>",
        f'<meta name="description" content="{_esc(page.description)}">',
    ]
    if page.listed:
        meta.append(f'<link rel="canonical" href="{here}">')
    else:
        meta.append('<meta name="robots" content="noindex">')
    meta += [
        f'<meta property="og:site_name" content="{SITE_NAME}">',
        f'<meta property="og:type" content="{"article" if page.lesson else "website"}">',
        f'<meta property="og:title" content="{_esc(page.title)}">',
        f'<meta property="og:description" content="{_esc(page.description)}">',
        f'<meta property="og:url" content="{here}">',
        f'<meta property="og:image" content="{image}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<link rel="preload" href="{root}data.json" as="fetch" crossorigin>',
        *(f'<link rel="modulepreload" href="{root}{name}">' for name in modules),
    ]
    if page.listed:
        meta.append(_json_ld(page, here, url))
    return "\n  ".join(meta)


def _json_ld(page: SitePage, here: str, url: str) -> str:
    provider = {"@type": "Organization", "name": SITE_NAME, "url": urljoin(url, "../")}
    graph = [
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": name,
                    "item": urljoin(url, urls.public_path(route)),
                }
                for i, (name, route) in enumerate(_breadcrumbs(page))
            ],
        }
    ]
    if page.lesson:
        graph.append(
            {
                "@type": "LearningResource",
                "name": page.title,
                "description": page.description,
                "url": here,
                "isAccessibleForFree": True,
                "inLanguage": "en",
                "provider": provider,
            }
        )
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'<script type="application/ld+json">{data.replace("<", chr(92) + "u003c")}</script>'


def _breadcrumbs(page: SitePage) -> list[tuple[str, str]]:
    trail = [step for step in page.trail if step[1] != page.route]
    return [*trail, (_plain(page.title), page.route)]


NAV = [
    ("#/coding", "Coding"),
    ("#/algo", "Algorithms"),
    ("#/design", "System design"),
    ("#/behavioral", "Behavioral"),
    ("#/tech", "Tech"),
    ("#/plan", "Plan"),
    ("#/history", "History"),
]


def _topnav(active: str) -> str:
    """common.js's topnav()."""
    links = "".join(
        f'<a href="{route}" class="{"active" if route == active else ""}">{label}</a>'
        for route, label in NAV
    )
    return (
        '<header class="topnav"><a class="brand" href="/"><span class="brand-mark">&lt;/&gt;'
        f'</span><span class="brand-name">{SITE_NAME}</span></a><nav>{links}</nav>'
        '<span class="nav-spacer"></span><a class="nav-out" href="/jobs/">Job search →</a></header>'
    )


# -- text --------------------------------------------------------------------------------
_esc = html.escape


def _plain(markup: str) -> str:
    """The text of some HTML, on one line."""
    text = re.sub(r"<(style|svg|pre)\b.*?</\1>", " ", markup, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


def excerpt(text: str, limit: int = 158) -> str:
    """`text` cut at a word so it fits a search result."""
    text = re.sub(r"\s+([.,;:!?)])", r"\1", re.sub(r"\s+", " ", text)).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:.(") + "…"


def _count(n: int, word: str) -> str:
    return f"{n} {word}{'' if n == 1 else 's'}"


def _items(texts) -> str:
    return "".join(f"<li>{_esc(t)}</li>" for t in texts)


def _back(route: str, label: str) -> str:
    return f'<p class="faint crumbs"><a href="{route}">← {_esc(label)}</a></p>'


def _tabs(base: str, views: list[tuple[str, str]], active: str) -> str:
    links = "".join(
        f'<a class="tab {"active" if view == active else ""}" href="{base}/{view}">{label}</a>'
        for view, label in views
    )
    return f'<div class="tabs">{links}</div>'


def _study(base: str, views: list[tuple[str, str]], active: str, body: str) -> str:
    """The panel under a problem's title: tabs for its views, one of them open."""
    return (
        f'<div class="review-tabs flush">{_tabs(base, views, active)}'
        f'<div class="review-panel md algo-study">{body}</div></div>'
    )


def _question(body: str) -> str:
    """The question itself, folded: reading it spoils a cold timed attempt."""
    return (
        '<details class="question" id="question"><summary>Read the question</summary>'
        f'<div class="md">{body}</div></details>'
    )


# -- the pages ---------------------------------------------------------------------------
def all_pages(data: dict[str, dict]) -> Iterator[SitePage]:
    yield _home()
    yield from _coding(data)
    yield from _algorithms(data)
    yield from _design(data)
    yield from _behavioral(data)
    yield from _tech(data)
    yield SitePage(
        route="#/plan",
        title="Interview plan",
        description="A day-by-day practice plan for an interview you have coming up.",
        body="<h1>Interview plan</h1><p class='lead'>Loading…</p>",
        nav="#/plan",
        listed=False,
    )
    yield SitePage(
        route="#/history",
        title="History",
        description="Your practice attempts, saved in this browser.",
        body="<h1>History</h1><p class='lead'>Loading…</p>",
        nav="#/history",
        listed=False,
    )


def _track_card(route: str, mark: str, title: str, text: str, facts: list[str], cls="") -> str:
    return (
        f'<a class="track-card" href="{route}"><div class="track-head">'
        f'<span class="track-mark {cls}">{mark}</span><h2>{title}</h2></div><p>{text}</p>'
        f'<ul class="track-facts">{_items(facts)}</ul>'
        '<div class="track-foot"><span></span><span class="track-cta">Open →</span></div></a>'
    )


def _home() -> SitePage:
    minutes = config.ALGO_MINUTES
    cards = [
        _track_card(
            "#/coding",
            "&lt;/&gt;",
            "Coding assessment",
            "One problem in four levels, in Python, Java or C++. Pass every shown and hidden test "
            "to unlock the next.",
            [
                _count(len(problems.list_problems()), "problem"),
                f"{config.TIME_LIMIT_SECONDS // 60} min",
                "auto-graded",
            ],
        ),
        _track_card(
            "#/algo",
            "{ }",
            "Algorithms",
            "Classic interview problems in Python, Java or C++. Hidden tests include inputs only "
            "an efficient algorithm finishes in time.",
            [
                _count(len(algorithms.list_problems()), "problem"),
                f"{minutes['Easy']}–{minutes['Hard']} min",
                "auto-graded",
            ],
            "algo",
        ),
        _track_card(
            "#/design",
            "◇",
            "System design",
            "One open-ended question on a whiteboard, with an AI interviewer and a reference "
            "design to compare with.",
            [
                _count(len(designs.list_questions()), "question"),
                f"{config.DESIGN_TIME_LIMIT_SECONDS // 60} min",
                "whiteboard",
            ],
            "design",
        ),
        _track_card(
            "#/behavioral",
            "“ ”",
            "Behavioral",
            "The questions about you: answer out loud or in writing, take follow-ups, and keep "
            "your stories ready.",
            [
                _count(len(behavioral.list_questions()), "question"),
                f"{config.BEHAVIORAL_MINUTES} min each",
                "story bank",
            ],
            "behavioral",
        ),
        _track_card(
            "#/tech",
            "&#9881;",
            "Tech investigations",
            "Deep dives into one technology at a time, each around a small project you can run.",
            [
                _count(len(pages.list_pages(tech.pages_dir())), "investigation"),
                "runnable code",
                "untimed",
            ],
            "tech",
        ),
    ]
    return SitePage(
        route="#/",
        title="Interview practice: coding, algorithms, system design, behavioral",
        description="Free timed practice for software engineering interviews: coding and algorithm "
        f"problems in {LANGUAGES}, system design on a whiteboard, and behavioral questions.",
        body="<h1>Interview practice</h1><p class='lead'>Timed rounds run like the real ones, with "
        "a review after each one.</p><div class='track-grid'>" + "".join(cards) + "</div>",
        nav="",
        trail=(),
    )


# coding ---------------------------------------------------------------------------------
_CODING = ("Coding assessment", "#/coding")
_CODING_VIEWS = [("question", "Question"), ("hints", "Hints"), ("reference", "Solution")]


def _coding(data: dict[str, dict]) -> Iterator[SitePage]:
    found = problems.list_problems()
    minutes = config.TIME_LIMIT_SECONDS // 60
    cards = "".join(
        f'<article class="problem-card"><span class="num">PROBLEM {p.number}</span>'
        f'<h3><a href="#/problem/{p.id}">{_esc(p.title)}</a></h3><p>{_esc(p.summary)}</p></article>'
        for p in found
    )
    yield SitePage(
        route="#/coding",
        title=f"{minutes}-minute coding assessment practice",
        description=f"{_count(len(found), 'coding assessment problem')} in four levels each, with "
        f"shown and hidden tests and a {minutes}-minute timer. {LANGUAGES}, free, in your browser.",
        body=f"<h1>{minutes}-minute coding assessment</h1><p class='lead'>Four levels per problem. "
        "Pass every shown and hidden test to unlock the next.</p>"
        f'<h2 class="section-title">Problems</h2><div class="problem-grid">{cards}</div>',
        nav="#/coding",
    )
    for p in found:
        details = data[f"data/coding/{p.id}.json"]
        base = f"#/problem/{p.id}"
        common = {"nav": "#/coding", "lesson": True}
        head = f"<h1>{_esc(p.title)}</h1><p class='lead'>{_esc(p.summary)}</p>"
        levels = "".join(
            f'<div class="level-block"><h3>Level {lv["level"]}: {_esc(lv["title"])}</h3>'
            f"{lv['statement_html']}</div>"
            for lv in details["levels"]
        )
        yield SitePage(
            route=base,
            title=f"{p.title}: {minutes}-minute coding assessment problem",
            description=excerpt(
                f"{p.summary} Four levels with hidden tests, in {LANGUAGES}, against the clock."
            ),
            body=f"{_back(*reversed(_CODING))}{head}"
            f'<div class="overview-actions"><button class="primary" disabled>Start a timed attempt'
            f'</button><a class="button" href="{base}/hints">Hints</a>'
            f'<a class="button" href="{base}/reference">Solution</a></div>{_question(levels)}',
            trail=(HOME, _CODING),
            **common,
        )
        trail = (HOME, _CODING, (p.title, base))
        yield SitePage(
            route=f"{base}/hints",
            title=f"{p.title}: hints",
            description=excerpt(f"Design hints for {p.title}. {_plain(details['hints_html'])}"),
            body=_back(base, p.title)
            + head
            + _study(base, _CODING_VIEWS, "hints", details["hints_html"]),
            trail=trail,
            **common,
        )
        code = {"python": details["reference_code"], **details["references"]}
        code = {lang: text for lang, text in code.items() if text}
        yield SitePage(
            route=f"{base}/reference",
            title=f"{p.title}: solution and analysis",
            description=excerpt(
                f"{p.title} solved in {LANGUAGES}. {_plain(details['analysis_html'])}"
            ),
            body=_back(base, p.title)
            + head
            + _study(
                base,
                _CODING_VIEWS,
                "reference",
                f"{details['analysis_html']}<h2>Reference solution</h2>"
                f"{algorithms.langs_html(code)}",
            ),
            trail=trail,
            **common,
        )


# algorithms -----------------------------------------------------------------------------
_ALGO = ("Algorithms", "#/algo")
_ALGO_VIEWS = [("question", "Question"), ("hints", "Hints"), ("solution", "Solution")]


def _difficulty(name: str) -> str:
    return f'<span class="diff {name.lower()}">{name}</span>'


def _algorithms(data: dict[str, dict]) -> Iterator[SitePage]:
    found = algorithms.list_problems()
    minutes = config.ALGO_MINUTES
    cards = "".join(
        f'<article class="problem-card algo-card"><div class="card-top"><span class="num">'
        f'#{p.number}</span>{_difficulty(p.difficulty)}<span class="faint">{p.minutes} min</span>'
        f'</div><h3><a href="#/algo/problem/{p.id}">{_esc(p.title)}</a></h3>'
        f'<div class="pattern-chips">'
        + "".join(f'<span class="chip">{_esc(x)}</span>' for x in p.patterns)
        + "</div></article>"
        for p in found
    )
    yield SitePage(
        route="#/algo",
        title="Algorithm interview practice with hidden tests",
        description=f"{_count(len(found), 'algorithm interview problem')} with a timer, hidden "
        f"tests and explained solutions in {LANGUAGES}. Runs in your browser, free.",
        body="<h1>Algorithm interview practice</h1><p class='lead'>"
        f"{minutes['Easy']} minutes for Easy, {minutes['Medium']} for Medium, {minutes['Hard']} "
        "for Hard. <strong>Run</strong> checks the examples; <strong>Submit</strong> adds hidden "
        "tests, including inputs only an efficient algorithm finishes in time.</p>"
        + _foundations("algo", algorithms.foundations_dir())
        + f'<h2 class="section-title">Problems</h2><div class="problem-grid">{cards}</div>',
        nav="#/algo",
    )
    for p in found:
        details = data[f"data/algo/{p.id}.json"]
        base = f"#/algo/problem/{p.id}"
        common = {"nav": "#/algo", "lesson": True}
        head = (
            f"<h1>{_esc(p.title)}</h1><p class='lead'>{_difficulty(p.difficulty)} "
            f'<span class="faint">#{p.number} · {p.minutes}-minute session · '
            f"{_esc(', '.join(p.patterns))}</span></p>"
        )
        yield SitePage(
            route=base,
            title=f"{p.title}: {p.difficulty.lower()} algorithm interview problem",
            description=excerpt(
                f"{_plain(details['statement_html'])}",
            ),
            body=f"{_back(*reversed(_ALGO))}{head}"
            f'<div class="overview-actions"><button class="primary" disabled>Start a timed attempt'
            f'</button><a class="button" href="{base}/hints">Hints</a>'
            f'<a class="button" href="{base}/solution">Solution</a></div>'
            f"{_question(details['statement_html'])}",
            trail=(HOME, _ALGO),
            **common,
        )
        trail = (HOME, _ALGO, (p.title, base))
        yield SitePage(
            route=f"{base}/hints",
            title=f"{p.title}: hints",
            description=excerpt(
                f"Hints for {p.title}, one step at a time. {_plain(details['hints_html'])}"
            ),
            body=_back(base, p.title)
            + head
            + _study(
                base,
                _ALGO_VIEWS,
                "hints",
                _foundation_chips(details["foundations"]) + details["hints_html"],
            ),
            trail=trail,
            **common,
        )
        yield SitePage(
            route=f"{base}/solution",
            title=f"{p.title}: explained solution in {LANGUAGES}",
            description=excerpt(_plain(details["explanation_html"])),
            body=_back(base, p.title)
            + head
            + _study(
                base,
                _ALGO_VIEWS,
                "solution",
                _foundation_chips(details["foundations"]) + details["explanation_html"],
            ),
            trail=trail,
            **common,
        )
    yield from _learn(
        data,
        "algo",
        algorithms.foundations_dir(),
        "Algorithms foundations",
        "The data structures and patterns behind algorithm interview questions, with diagrams.",
        _ALGO,
    )


def _foundation_chips(links: list[dict]) -> str:
    if not links:
        return ""
    chips = " ".join(
        f'<a class="chip link" href="{_esc(f["href"])}">{_esc(f["title"])} '
        f'<span class="faint">· {_esc(f["page_title"])}</span></a>'
        for f in links
    )
    return (
        '<div class="callout info hint-box"><div><strong>Foundations to review:</strong> '
        f"{chips}</div></div>"
    )


# system design --------------------------------------------------------------------------
_DESIGN = ("System design", "#/design")
_DESIGN_VIEWS = [("hints", "Hints"), ("reference", "Reference design")]


def _design(data: dict[str, dict]) -> Iterator[SitePage]:
    found = designs.list_questions()
    minutes = config.DESIGN_TIME_LIMIT_SECONDS // 60
    cards = "".join(
        f'<article class="problem-card"><span class="num">QUESTION {q.number}</span>'
        f'<h3><a href="#/design/question/{q.id}">{_esc(q.title)}</a></h3>'
        f"<p>{_esc(q.prompt)}</p></article>"
        for q in found
    )
    yield SitePage(
        route="#/design",
        title="System design interview practice",
        description=f"{_count(len(found), 'system design question')} with a whiteboard, a "
        f"{minutes}-minute timer, an AI interviewer and reference designs. Free, in your browser.",
        body="<h1>System design practice</h1><p class='lead'>One deliberately vague question, "
        f"{minutes} minutes. Set the scope and design it on a whiteboard, then compare with a "
        "reference design and tick off what you covered.</p>"
        '<p class="faint"><a href="#/design/framework">Framework guide →</a> how to pace the round '
        "and what interviewers grade.</p>"
        + _foundations("design", designs.foundations_dir())
        + f'<h2 class="section-title">Questions</h2><div class="problem-grid">{cards}</div>',
        nav="#/design",
    )
    framework = data["data/design/framework.json"]
    if framework["guide_html"]:
        yield SitePage(
            route="#/design/framework",
            title=f"The {minutes}-minute system design framework",
            description=excerpt(_plain(framework["guide_html"])),
            body=f"{_back(*reversed(_DESIGN))}<h1>The {minutes}-minute framework</h1>"
            f'<div class="md">{framework["guide_html"]}</div>'
            '<h2 class="section-title">One-page checklist</h2>'
            f'<ul class="checks static">{_items(designs.checklist())}</ul>',
            nav="#/design",
            trail=(HOME, _DESIGN),
            lesson=True,
            main_class="page guide",
        )
    for q in found:
        details = data[f"data/design/{q.id}.json"]
        base = f"#/design/question/{q.id}"
        common = {"nav": "#/design", "lesson": True}
        head = f"<h1>{_esc(q.title)}</h1><p class='lead'>{_esc(q.prompt)}</p>"
        yield SitePage(
            route=base,
            title=f"{q.title}: system design interview question",
            description=excerpt(f"{q.prompt} Practise it on a whiteboard in {minutes} minutes."),
            body=f"{_back(*reversed(_DESIGN))}{head}"
            f'<div class="overview-actions"><button class="primary" disabled>Start a timed attempt'
            f'</button><a class="button" href="{base}/hints">Hints</a>'
            f'<a class="button" href="{base}/reference">Reference design</a></div>',
            trail=(HOME, _DESIGN),
            **common,
        )
        trail = (HOME, _DESIGN, (q.title, base))
        hints = details["hints"]
        blocks = " ".join(f'<span class="chip">{_esc(b)}</span>' for b in hints["building_blocks"])
        yield SitePage(
            route=f"{base}/hints",
            title=f"{q.title}: system design hints",
            description=excerpt(f"Where the difficulty is in {q.title}: {hints['hard_part']}"),
            body=_back(base, q.title)
            + head
            + _study(
                base,
                _DESIGN_VIEWS,
                "hints",
                '<div class="callout info hint-box"><div><strong>The hard part:</strong> '
                f"{_esc(hints['hard_part'])}</div><div><strong>Building blocks it tests:</strong> "
                f"{blocks}</div></div>{_foundation_chips(hints['foundations'])}",
            ),
            trail=trail,
            **common,
        )
        yield SitePage(
            route=f"{base}/reference",
            title=f"{q.title}: reference system design",
            description=excerpt(_plain(details["reference_html"])),
            body=_back(base, q.title)
            + head
            + _study(
                base,
                _DESIGN_VIEWS,
                "reference",
                f"{details['reference_html']}<h3>What a strong answer covers</h3>"
                f"<ul>{_items(q.key_points)}</ul>",
            ),
            trail=trail,
            **common,
        )
    yield from _learn(
        data,
        "design",
        designs.foundations_dir(),
        "System design foundations",
        "The concepts behind system design interview questions, with diagrams.",
        _DESIGN,
    )


# behavioral -----------------------------------------------------------------------------
_BEHAVIORAL = ("Behavioral", "#/behavioral")
_PARTS = [("situation", "Situation"), ("task", "Task"), ("action", "Action"), ("result", "Result")]


def _behavioral(data: dict[str, dict]) -> Iterator[SitePage]:
    found = behavioral.list_questions()
    if not found:
        return
    content = data["data/behavioral/all.json"]
    cards = "".join(
        f'<article class="problem-card"><span class="num">{_esc(q.theme).upper()}</span>'
        f'<h3><a href="#/behavioral/question/{q.id}">{_esc(q.title)}</a></h3>'
        f"<p>{_esc(q.prompt)}</p></article>"
        for q in found
    )
    yield SitePage(
        route="#/behavioral",
        title="Behavioral interview practice for engineers",
        description=f"{_count(len(found), 'behavioral interview question')} for software "
        "engineers: answer out loud or in writing, take follow-up questions, and build a bank of "
        "stories.",
        body="<h1>Behavioral interview practice</h1><p class='lead'>Answer out loud or in writing, "
        "take follow-up questions, then check your answer against what interviewers listen for.</p>"
        + (
            '<p class="faint"><a href="#/behavioral/guide">Guide →</a> how the round is graded and '
            "how to prepare for it.</p>"
            if content["guide"]
            else ""
        )
        + f'<h2 class="section-title">Questions</h2><div class="problem-grid">{cards}</div>',
        nav="#/behavioral",
    )
    if content["guide"]:
        yield _study_page(
            content["guide"], "#/behavioral/guide", "#/behavioral", (HOME, _BEHAVIORAL)
        )
    for q in found:
        details = content["details"][q.id]
        outline = "".join(
            f"<li><strong>{label}:</strong> {_esc(details['outline'][key])}</li>"
            for key, label in _PARTS
        )
        yield SitePage(
            route=f"#/behavioral/question/{q.id}",
            title=f"{q.title}: behavioral interview question",
            description=excerpt(f"{q.prompt} What interviewers listen for: {details['looks_for']}"),
            body=f"{_back(*reversed(_BEHAVIORAL))}<h1>{_esc(q.title)}</h1>"
            f"<p class='lead'>{_esc(q.prompt)}</p><div class='overview-actions'>"
            '<button class="primary" disabled>Start a timed answer</button></div>'
            f'<div class="md algo-study"><h2>What they listen for</h2><p>'
            f"{_esc(details['looks_for'])}</p><h2>A good answer</h2>"
            f"<ul>{_items(details['key_points'])}</ul><h2>Outline</h2><ul>{outline}</ul>"
            f"<h2>What goes wrong</h2><ul>{_items(details['pitfalls'])}</ul>"
            f"<h2>Follow-ups to expect</h2><ul>{_items(details['follow_ups'])}</ul>"
            f"<h2>For senior roles</h2><p>{_esc(details['senior'])}</p>"
            f"<h2>Example answer</h2>{details['example_html']}</div>",
            nav="#/behavioral",
            trail=(HOME, _BEHAVIORAL),
            lesson=True,
        )


# study pages ----------------------------------------------------------------------------
def _foundations(track: str, folder: Path) -> str:
    """The Foundations block of a track's list page."""
    found = pages.list_pages(folder)
    if not found:
        return ""
    cards = "".join(
        f'<a class="learn-card" href="#/{track}/learn/{p.slug}"><span class="num">{i + 1}</span>'
        f"<h3>{_esc(p.title)}</h3><p>{_esc(p.summary)}</p></a>"
        for i, p in enumerate(found)
    )
    return f'<h2 class="section-title">Foundations</h2><div class="learn-grid">{cards}</div>'


def _learn(data, track, folder, title, description, parent) -> Iterator[SitePage]:
    """A track's foundations pages, and their index."""
    found = pages.list_pages(folder)
    if not found:
        return
    base = f"#/{track}/learn"
    yield SitePage(
        route=base,
        title=title,
        description=description,
        body=f"{_back(*reversed(parent))}<h1>{title}</h1><p class='lead'>The concepts the "
        f"questions build on, with diagrams.</p>{_index_items(base, found)}",
        nav=parent[1],
        trail=(HOME, parent),
        lesson=True,
    )
    for p in found:
        yield _study_page(
            data[f"data/learn-{track}/{p.slug}.json"],
            f"{base}/{p.slug}",
            parent[1],
            (HOME, parent, (title, base)),
        )


def _index_items(base: str, found: list[pages.Page]) -> str:
    out = []
    for i, p in enumerate(found):
        sections = "".join(
            f'<li><a href="{base}/{p.slug}/{s["id"]}">{_esc(s["title"])}</a></li>'
            for s in p.sections()
        )
        out.append(
            f'<section class="learn-index-item"><h2><span class="num">{i + 1}</span>'
            f'<a href="{base}/{p.slug}">{_esc(p.title)}</a></h2><p class="dim">{_esc(p.summary)}'
            f'</p><ul class="learn-sections">{sections}</ul></section>'
        )
    return "".join(out)


def _study_page(page: dict, route: str, nav: str, trail: tuple) -> SitePage:
    toc = "".join(
        f'<li><a href="{route}/{s["id"]}">{_esc(s["title"])}</a></li>' for s in page["toc"]
    )
    base = route.rsplit("/", 1)[0]
    pager = "".join(
        f'<a class="learn-nav {side}" href="{base}/{card["slug"]}"><span class="faint">'
        f"{label}</span>{_esc(card['title'])}</a>"
        if (card := page[side])
        else "<span></span>"
        for side, label in (("prev", "← Previous"), ("next", "Next →"))
    )
    crumbs = " · ".join(
        f'<a href="{to}">{"← " if i == 0 else ""}{_esc(name)}</a>'
        for i, (name, to) in enumerate(trail[1:])
    )
    return SitePage(
        route=route,
        title=page["title"],
        description=excerpt(page["summary"]),
        body=f'<div class="learn-layout"><aside class="learn-toc"><h4>{_esc(page["title"])}</h4>'
        f'<ul>{toc}</ul></aside><article class="learn-article"><p class="faint crumbs">{crumbs}</p>'
        f'<h1>{_esc(page["title"])}</h1><div class="md learn-body">{page["html"]}</div>'
        f'<div class="learn-pager">{pager}</div></article></div>',
        nav=nav,
        trail=trail,
        lesson=True,
        main_class="page learn-page",
    )


_TECH = ("Tech investigations", "#/tech")


def _tech(data: dict[str, dict]) -> Iterator[SitePage]:
    found = pages.list_pages(tech.pages_dir())
    yield SitePage(
        route="#/tech",
        title="Tech investigations: one technology, one small project",
        description="Deep dives into one technology at a time, each built around a small complete "
        "project, with the interview questions it prepares you for.",
        body=f"{_back(HOME[1], 'Home')}<h1>Tech investigations</h1><p class='lead'>One technology "
        "per guide, built around a small, complete project: the files, the choices behind them, "
        f"and the interview questions they prepare you for.</p>{_index_items('#/tech', found)}",
        nav="#/tech",
    )
    for p in found:
        route = f"#/tech/{p.slug}"
        yield _study_page(data[f"data/learn-tech/{p.slug}.json"], route, "#/tech", (HOME, _TECH))
        project = data.get(f"data/learn-tech/{p.slug}.files.json")
        if project is None:
            continue
        files = "".join(
            f'<li><a href="{route}/files/{quote(f["path"])}">{_esc(f["path"])}</a></li>'
            for f in project["files"]
        )
        yield SitePage(
            route=f"{route}/files",
            title=f"{p.title}: the finished code",
            description=f"Browse the finished project of the {p.title} guide.",
            body=f"{_back(route, p.title)}<h1>{_esc(p.title)}</h1><ul>{files}</ul>",
            nav="#/tech",
            trail=(HOME, _TECH, (p.title, route)),
            listed=False,
            main_class="page files-page",
        )
