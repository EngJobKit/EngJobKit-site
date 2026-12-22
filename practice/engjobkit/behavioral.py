"""Behavioral interview questions and the guide page, from behavioral/.

questions.json is a list: each question's prompt and theme, and the review material
that opens after an attempt (what the interviewer looks for, the key points of a good answer,
pitfalls, follow-up questions, an outline to fill in, and an example answer in markdown).
guide.md is one study page, like the foundations pages (pages.py).
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from . import config, pages
from .problems import render_markdown


@dataclass(frozen=True)
class Question:
    id: str
    number: int
    title: str
    prompt: str
    theme: str
    data: dict  # the question as written in questions.json

    @property
    def key_points(self) -> list[str]:
        return self.data["key_points"]

    def public(self) -> dict:
        """What anyone may see, including during a session, and how many key points there are."""
        return {
            "id": self.id,
            "number": self.number,
            "title": self.title,
            "prompt": self.prompt,
            "theme": self.theme,
            "points": len(self.key_points),
        }

    def material(self) -> dict:
        """The review material: shown after a session, or when you open the question's page."""
        names = ("looks_for", "key_points", "pitfalls", "follow_ups", "outline", "senior")
        return {
            **{name: self.data[name] for name in names},
            "example_html": render_markdown(self.data["example_md"]),
        }


def _questions_path() -> Path:
    return config.BEHAVIORAL_DIR / "questions.json"


def list_questions() -> list[Question]:
    if not _questions_path().exists():
        return []
    data = json.loads(_questions_path().read_text(encoding="utf-8"))
    keys = ("id", "number", "title", "prompt", "theme")
    found = [Question(**{key: q[key] for key in keys}, data=q) for q in data]
    return sorted(found, key=lambda q: q.number)


def themes() -> list[str]:
    """The themes, in the order the questions introduce them."""
    return list(dict.fromkeys(q.theme for q in list_questions()))


def guide() -> dict | None:
    """guide.md as a study page's payload, or None if it isn't there."""
    path = config.BEHAVIORAL_DIR / "guide.md"
    return pages.single(path) if path.exists() else None
