"""The practice section's public addresses: static/routes.js for the build.

Content links to pages by route ("#/algo/problem/a05_coin_change"); each public route has an
address (algorithms/coin-change/) where the build writes a page (sitepages.py). Keep this in step
with routes.js: tests/js/routes.test.mjs checks every written page against it.
"""

from __future__ import annotations

import re

_LEARN = {"algo": "algorithms/learn/", "design": "system-design/learn/"}
_ID = r"[\w-]+"


def slug_of(item_id: str) -> str:
    """The id as it is in an address: coin-change for a05_coin_change."""
    return re.sub(r"^[a-z]\d+_", "", item_id).replace("_", "-")


def _views(folder: str, views: dict[str, str]):
    return lambda i, view=None: f"{folder}/{slug_of(i)}/{views.get(view or '', '')}"


def _at(section: str | None) -> str:
    return f"#{section}" if section else ""


_PUBLIC = [
    (r"#/?", lambda: ""),
    (r"#/coding", lambda: "coding/"),
    (
        rf"#/problem/({_ID})(?:/(question|hints|reference))?",
        _views("coding", {"question": "#question", "hints": "hints/", "reference": "solution/"}),
    ),
    (r"#/algo", lambda: "algorithms/"),
    (
        rf"#/algo/problem/({_ID})(?:/(question|hints|solution))?",
        _views("algorithms", {"question": "#question", "hints": "hints/", "solution": "solution/"}),
    ),
    (r"#/design", lambda: "system-design/"),
    (r"#/design/framework", lambda: "system-design/framework/"),
    (
        rf"#/design/question/({_ID})(?:/(hints|reference))?",
        _views("system-design", {"hints": "hints/", "reference": "reference/"}),
    ),
    (
        rf"#/(algo|design)/learn(?:/({_ID}))?(?:/({_ID}))?",
        lambda track, page, section: _LEARN[track] + (f"{page}/{_at(section)}" if page else ""),
    ),
    (r"#/behavioral", lambda: "behavioral/"),
    (rf"#/behavioral/guide(?:/({_ID}))?", lambda section: f"behavioral/guide/{_at(section)}"),
    (rf"#/behavioral/question/({_ID})", lambda i: f"behavioral/{slug_of(i)}/"),
    (
        rf"#/tech/({_ID})/files(?:/(.+))?",
        lambda slug, file: f"tech/{slug}/files/{_at(file)}",
    ),
    (
        rf"#/tech(?:/({_ID}))?(?:/({_ID}))?",
        lambda slug, section: "tech/" + (f"{slug}/{_at(section)}" if slug else ""),
    ),
    (r"#/history", lambda: "history/"),
    (r"#/plan", lambda: "plan/"),
]


def public_path(route: str) -> str | None:
    """A route's address relative to the practice section's front page; None if it's private."""
    for pattern, address in _PUBLIC:
        if m := re.fullmatch(pattern, route):
            return address(*m.groups())
    return None


def real_links(html: str, root: str) -> str:
    """`html` with its links to public routes pointing at their addresses. `root` leads from the
    page to the section's front page: "" or "../" or "../../"..."""

    def link(m: re.Match) -> str:
        path = public_path(m.group(1))
        return m.group(0) if path is None else f'href="{(root + path) or "./"}"'

    return re.sub(r'href="(#/[^"]*)"', link, html)
