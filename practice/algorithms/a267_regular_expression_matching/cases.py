"""Tests for Regular Expression Matching. Expected outputs come from solution.py, checked against
brute() (Python's own re.fullmatch, which supports exactly this syntax) on every small case and on
random ones.

The time-limited tests defeat backtracking without a memo (naive() below): each has many ways to
split the string among the stars, and every one of them fails, or the one that works is found
last. They do so whichever choice a backtracking solution tries first at a star. Python's re
module also backtracks, and takes seconds on two of them."""

import random
import re

SHOWN = [
    {"name": "Example 1", "args": ("abbbc", "ab*c"), "expect": True},
    {"name": "Example 2", "args": ("abcd", "ab*c"), "expect": False},
    {"name": "Example 3", "args": ("", "q*r*"), "expect": True},
    {"name": "Example 4", "args": ("aaa", "a*aa"), "expect": True},
]

HIDDEN = [
    {"name": "both empty", "args": ("", ""), "expect": True},
    {"name": "empty pattern, non-empty string", "args": ("a", ""), "expect": False},
    {"name": "empty string, a letter left over", "args": ("", "a*b"), "expect": False},
    {"name": "a dot matches exactly one character", "args": ("", "."), "expect": False},
    {"name": "dot star matches anything", "args": ("xyzzy", ".*"), "expect": True},
    {"name": "the match must cover the start too", "args": ("abc", "bc"), "expect": False},
    {"name": "a star applies to one element only", "args": ("abab", "ab*"), "expect": False},
    {"name": "a star taking zero copies", "args": ("b", "a*b"), "expect": True},
    {"name": "dot star must give back characters", "args": ("abcbc", "a.*bc"), "expect": True},
    {"name": "trailing stars", "args": ("a", "ab*c*"), "expect": True},
    {"name": "the pattern needs four a's", "args": ("aaa", "aaaaa*"), "expect": False},
    {"name": "long literal pattern", "args": ("abc" * 100, "a.c" * 100), "expect": True},
    # Backtracking without a memo tries every way of sharing the a's among the stars.
    {
        "name": "200 a's against twenty a*, then b",
        "args": ("a" * 200, "a*" * 20 + "b"),
        "expect": False,
        "limit_ms": 500,
    },
    {
        "name": "four .* and a missing c",
        "args": ("ab" * 150, ".*a" * 4 + ".*c"),
        "expect": False,
        "limit_ms": 500,
    },
    # True, but the working split is the last one found, whether a solution tries "skip the
    # star" or "take one more copy" first: the a*b* groups are slow for the first order, the
    # a* tail for the second.
    {
        "name": "a*b* groups, then an a* tail",
        "args": ("ab" * 25 + "c" + "a" * 40, "a*b*" * 25 + "c" + "a*" * 10 + "a" * 20),
        "expect": True,
        "limit_ms": 500,
    },
]


def brute(s, p):
    return re.fullmatch(p, s) is not None


def naive(s, p):
    """Plain backtracking, the usual first version: try skipping the star first, then taking
    one more copy. Exponential on the large tests."""

    def match(i, j):
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")
        if j + 1 < len(p) and p[j + 1] == "*":
            return match(i, j + 2) or (first and match(i + 1, j))
        return first and match(i + 1, j + 1)

    return match(0, 0)


def random_pattern(rng: random.Random, letters: str) -> str:
    parts = []
    for _ in range(rng.randint(0, 6)):
        element = rng.choice(letters + ".")
        parts.append(element + "*" if rng.random() < 0.4 else element)
    return "".join(parts)


def random_cases(rng: random.Random):
    for _ in range(300):
        letters = rng.choice(["a", "ab", "abc"])
        s = "".join(rng.choice(letters) for _ in range(rng.randint(0, 8)))
        if rng.random() < 0.5:
            # Build a pattern that matches s, then perhaps spoil it, so both answers are common.
            p = "".join(rng.choice([ch, ".", ch + "*" + ch]) for ch in s)
            if p and rng.random() < 0.5:
                k = rng.randrange(len(p))
                if p[k] != "*":
                    p = p[:k] + rng.choice(letters) + p[k + 1 :]
        else:
            p = random_pattern(rng, letters)
        yield s, p
