"""Tests for Maximum Number of Vowels in a Substring of Given Length."""

import random
import string

SHOWN = [
    {"name": "Example 1", "args": ("beautifulday", 4), "expect": 3},
    {"name": "Example 2", "args": ("rhythm", 2), "expect": 0},
    {"name": "Example 3", "args": ("queueing", 5), "expect": 5},
]

CONSONANTS = "".join(c for c in string.ascii_lowercase if c not in "aeiou")


def random_letters(n: int, k: int, seed: int) -> tuple[str, int]:
    rng = random.Random(seed)
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(n)), k


def vowels_at_the_end(n: int, k: int, seed: int) -> tuple[str, int]:
    """Mostly consonants, with vowels growing more common towards the end: the best window is the
    last one, and no window is all vowels, so there is no early exit."""
    rng = random.Random(seed)
    letters = []
    for i in range(n):
        pool = "aeiou" if rng.random() < 0.6 * i / n else CONSONANTS
        letters.append(rng.choice(pool))
    return "".join(letters), k


HIDDEN = [
    {"name": "one letter, a vowel", "args": ("e", 1), "expect": 1},
    {"name": "one letter, a consonant", "args": ("z", 1), "expect": 0},
    {"name": "k = 1", "args": ("bcdbca", 1), "expect": 1},
    {"name": "k = len(s)", "args": ("xyzae", 5), "expect": 2},
    {"name": "all vowels", "args": ("aeiouaeiou", 3), "expect": 3},
    {"name": "y is not a vowel", "args": ("yyyyay", 3), "expect": 1},
    {"name": "best window at the start", "args": ("aeixxxxxxa", 3), "expect": 3},
    {"name": "best window at the end", "args": ("axxxxxxoui", 3), "expect": 3},
    {"name": "vowels spread out", "args": ("abcdefghijklmnop", 5), "expect": 2},
    {"name": "every vowel", "args": ("thequickbrownfoxjumpsoverthelazydog", 7)},
    {"name": "repeated pattern", "args": ("babababab", 4), "expect": 2},
    {
        "name": "60,000 random letters, window of 30,000",
        "args": random_letters(60_000, 30_000, seed=121),
        "limit_ms": 500,
    },
    {
        "name": "60,000 letters, best window at the end",
        "args": vowels_at_the_end(60_000, 20_000, seed=1210),
        "limit_ms": 500,
    },
]


def brute(s, k):
    """Count the vowels of every window."""
    return max(sum(c in "aeiou" for c in s[i : i + k]) for i in range(len(s) - k + 1))


def naive(s, k):
    """The plausible O(n·k) approach, with the counting done at C speed by str.count."""
    return max(sum(map(s[i : i + k].count, "aeiou")) for i in range(len(s) - k + 1))


def random_cases(rng: random.Random):
    for _ in range(300):
        s = "".join(rng.choice("aeibcdy") for _ in range(rng.randint(1, 12)))
        yield (s, rng.randint(1, len(s)))
