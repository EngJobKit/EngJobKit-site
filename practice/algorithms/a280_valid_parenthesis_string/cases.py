"""Tests for Valid Parenthesis String. Expected outputs come from solution.py, checked against
brute(), which tries every choice for every wildcard (with a memo, so it stays polynomial)."""

import random
from functools import cache

SHOWN = [
    {"name": "Example 1", "args": ("(*()",), "expect": True},
    {"name": "Example 2", "args": ("*())",), "expect": True},
    {"name": "Example 3", "args": ("())*",), "expect": False},
]


def wildcards_then_closes(n: int) -> str:
    """n/2 wildcards, then n/2 ')': True (every wildcard opens). The set of possible open counts
    grows to n/2 + 1 values before it shrinks."""
    return "*" * (n // 2) + ")" * (n // 2)


def one_open_too_many(n: int, seed: int) -> str:
    """A random mix of '(' and '*', then a mix of ')' and '*', then a final '(' that can never be
    closed: False, but only the last character shows it."""
    rng = random.Random(seed)
    half = n // 2
    opening = "".join(rng.choice("(*") for _ in range(half))
    closing = "".join(rng.choice(")*") for _ in range(half - 1))
    return opening + closing + "("


HIDDEN = [
    {"name": "a lone (", "args": ("(",), "expect": False},
    {"name": "a lone )", "args": (")",), "expect": False},
    {"name": "a lone wildcard is empty", "args": ("*",), "expect": True},
    {"name": "backwards pair", "args": (")(",), "expect": False},
    {"name": "one wildcard closes, one vanishes", "args": ("(**",), "expect": True},
    {"name": "wildcards that must open", "args": ("**))",), "expect": True},
    {"name": "one ) too many", "args": ("*))",), "expect": False},
    {"name": "two wildcards close", "args": ("(((**)",), "expect": True},
    {"name": "one wildcard short", "args": ("((((**)",), "expect": False},
    {"name": "a wildcard can't close a later (", "args": ("*(",), "expect": False},
    {"name": "50 opens closed by 50 wildcards", "args": ("(" * 50 + "*" * 50,), "expect": True},
    {"name": "50 opens and 49 wildcards", "args": ("(" * 50 + "*" * 49,), "expect": False},
    {
        "name": "10,000 characters: wildcards, then closes",
        "args": (wildcards_then_closes(10_000),),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "10,000 characters, one ( too many at the end",
        "args": (one_open_too_many(10_000, 280),),
        "expect": False,
        "limit_ms": 500,
    },
]


def brute(s):
    """Try ')', nothing and '(' for every wildcard, remembering (position, open count) pairs
    already tried."""

    @cache
    def can_finish(i, opened):
        if opened < 0:
            return False  # a ')' closed nothing
        if i == len(s):
            return opened == 0
        if s[i] == "(":
            return can_finish(i + 1, opened + 1)
        if s[i] == ")":
            return can_finish(i + 1, opened - 1)
        return any(can_finish(i + 1, opened + d) for d in (1, 0, -1))

    return can_finish(0, 0)


def naive(s):
    """The O(n²) DP the large tests must reject: keep the whole set of possible open counts,
    rebuilt with set comprehensions after each character."""
    opens = {0}
    for ch in s:
        if ch == "(":
            opens = {c + 1 for c in opens}
        elif ch == ")":
            opens = {c - 1 for c in opens if c > 0}
        else:
            opens = {c + d for c in opens for d in (-1, 0, 1) if c + d >= 0}
        if not opens:
            return False
    return 0 in opens


def random_cases(rng: random.Random):
    for _ in range(400):
        n = rng.randint(1, 12)
        # Lean toward wildcards and balanced-ish strings, so both answers are common.
        yield ("".join(rng.choice("(()*)*") for _ in range(n)),)
