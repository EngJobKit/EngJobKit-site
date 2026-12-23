"""Tests for Removing Stars From a String. Expected outputs come from solution.py, checked
against brute(), which deletes the first star and the letter before it until no star is left.

No time limit here. brute() is O(n²), but in Python each step is a string slice, which copies
bytes at memory speed: on 10^5 characters it finishes in about a tenth of a second, so no
limit_ms can reject it without also failing correct solutions on a slow machine. The large
tests check correctness only, and the explanation says the interviewer still expects O(n)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("cod*ee**de",), "expect": "code"},
    {"name": "Example 2", "args": ("ab*c**",), "expect": ""},
    {"name": "Example 3", "args": ("pqr**s",), "expect": "ps"},
]


def random_valid(rng: random.Random, n: int, star_share: float, letters: str = "abc") -> str:
    """n characters, a star with probability star_share whenever a letter is there to take."""
    out, standing = [], 0
    for _ in range(n):
        if standing and rng.random() < star_share:
            out.append("*")
            standing -= 1
        else:
            out.append(rng.choice(letters))
            standing += 1
    return "".join(out)


HIDDEN = [
    {"name": "no stars", "args": ("keep",), "expect": "keep"},
    {"name": "one letter, one star", "args": ("a*",), "expect": ""},
    {"name": "every letter, then every star", "args": ("abc***",), "expect": ""},
    {"name": "a star after every letter", "args": ("a*b*c*",), "expect": ""},
    {"name": "stars reach past removed letters", "args": ("abc*d**e",), "expect": "ae"},
    {"name": "equal letters", "args": ("aaa*a",), "expect": "aaa"},
    {"name": "only the last letter survives", "args": ("x*y*z",), "expect": "z"},
    {"name": "only the first letter survives", "args": ("zab**",), "expect": "z"},
    {"name": "a word, then many pairs", "args": ("hello" + "x*" * 50,), "expect": "hello"},
    {
        "name": "1,000 random characters",
        "args": (random_valid(random.Random(131), 1_000, 0.4, "abcdefghijklmnopqrstuvwxyz"),),
    },
    {
        "name": "60,000 characters: every letter, then every star",
        "args": ("ab" * 15_000 + "*" * 30_000,),
        "expect": "",
    },
    {
        "name": "90,000 random characters, about a third of them stars",
        "args": (random_valid(random.Random(1310), 90_000, 0.35),),
    },
]


def brute(s):
    """Delete the first star and the letter just before it, until no star is left. The first
    star always has a letter just before it: nothing before it is a star."""
    while "*" in s:
        i = s.index("*")
        s = s[: i - 1] + s[i + 1 :]
    return s


def random_cases(rng: random.Random):
    for _ in range(400):
        yield (random_valid(rng, rng.randint(1, 14), rng.choice([0.2, 0.5, 0.8])),)
