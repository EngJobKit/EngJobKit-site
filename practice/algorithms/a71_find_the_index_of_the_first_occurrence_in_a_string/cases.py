"""Tests for Find the Index of the First Occurrence in a String. Expected outputs come from
solution.py, checked against brute().

The O(n·m) scan written with slices (haystack[i : i + m] == needle) runs at C speed and finishes
the worst case at these sizes in milliseconds, so no time limit can separate it from KMP: the
large tests are the scan's worst cases, and they check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("banana", "ana"), "expect": 1},
    {"name": "Example 2", "args": ("mississippi", "issip"), "expect": 4},
    {"name": "Example 3", "args": ("abc", "abcd"), "expect": -1},
]


def random_text(n: int, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice("ab") for _ in range(n))


TEXT = random_text(10_000, 71)

HIDDEN = [
    {"name": "identical strings", "args": ("abc", "abc"), "expect": 0},
    {"name": "one character, found", "args": ("a", "a"), "expect": 0},
    {"name": "one character, missing", "args": ("a", "b"), "expect": -1},
    {"name": "match at the start", "args": ("abxxxx", "ab"), "expect": 0},
    {"name": "match at the very end", "args": ("xxxxab", "ab"), "expect": 4},
    {"name": "several occurrences", "args": ("abcabcabc", "cab"), "expect": 2},
    {"name": "a reset to 0 would miss it", "args": ("aaab", "aab"), "expect": 1},
    {"name": "fall back to a border", "args": ("abababc", "ababc"), "expect": 2},
    {
        "name": "a false start overlapping the match",
        "args": ("aabaaabaaac", "aabaaac"),
        "expect": 4,
    },
    {"name": "almost there, but missing", "args": ("aaaaaaab", "aaac"), "expect": -1},
    {
        "name": "10,000 a's then b, needle of 4,999 a's then b",
        "args": ("a" * 9_999 + "b", "a" * 4_999 + "b"),
        "expect": 5_000,
    },
    {
        "name": "10,000 a's, needle of 5,000 a's then b",
        "args": ("a" * 10_000, "a" * 5_000 + "b"),
        "expect": -1,
    },
    {"name": "random a/b text, a needle cut from near the end", "args": (TEXT, TEXT[9_000:9_030])},
    {"name": "periodic text, missing needle", "args": ("ab" * 5_000, "ab" * 2_000 + "b")},
]


def brute(haystack, needle):
    return haystack.find(needle)


def random_cases(rng: random.Random):
    for _ in range(400):
        haystack = "".join(rng.choice("ab") for _ in range(rng.randint(1, 14)))
        if rng.random() < 0.5:  # a needle cut from the haystack, so there is a match
            i = rng.randrange(len(haystack))
            needle = haystack[i : rng.randint(i + 1, len(haystack))]
        else:
            needle = "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
        yield (haystack, needle)
