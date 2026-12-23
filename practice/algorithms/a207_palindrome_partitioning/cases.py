"""Tests for Palindrome Partitioning. The answer is a list of ways in any order, but the pieces
inside each way keep their order ("compare": "unordered" in problem.json).

There is no time limit: with at most 16 letters, even trying all 2**15 sets of cuts finishes
quickly, so the tests check correctness only. The answers are kept under about a thousand ways,
since sixteen equal letters would have 32,768."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ("abba",),
        "expect": [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]],
    },
    {
        "name": "Example 2",
        "args": ("aabcb",),
        "expect": [
            ["a", "a", "b", "c", "b"],
            ["aa", "b", "c", "b"],
            ["a", "a", "bcb"],
            ["aa", "bcb"],
        ],
    },
    {"name": "Example 3", "args": ("z",), "expect": [["z"]]},
]

HIDDEN = [
    {"name": "two equal letters", "args": ("oo",), "expect": [["o", "o"], ["oo"]]},
    {"name": "two different letters", "args": ("ab",), "expect": [["a", "b"]]},
    {
        "name": "16 letters, no long palindrome",
        "args": ("abcdefghijklmnop",),
        "expect": [list("abcdefghijklmnop")],
    },
    {"name": "a palindrome at the end", "args": ("xyzzy",)},
    {"name": "one long palindrome", "args": ("racecar",)},
    {"name": "nested palindromes", "args": ("abacaba",)},
    {"name": "four pairs", "args": ("aabbccdd",)},
    {"name": "overlapping palindromes", "args": ("mississippi",)},
    {"name": "several palindromic words", "args": ("noonabbadeified",)},
    {"name": "a repeated palindrome", "args": ("abcbaabcbaabcba",)},
    {"name": "eleven equal letters, 1,024 ways", "args": ("a" * 11,)},
    {"name": "16 letters, alternating", "args": ("ab" * 8,)},
]


def brute(s):
    """Every set of cuts (one bit per gap between letters), kept when every piece reads the
    same backwards."""
    n = len(s)
    out = []
    for mask in range(1 << (n - 1)):
        pieces, start = [], 0
        for gap in range(n - 1):
            if mask >> gap & 1:
                pieces.append(s[start : gap + 1])
                start = gap + 1
        pieces.append(s[start:])
        if all(p == p[::-1] for p in pieces):
            out.append(pieces)
    return out


def random_cases(rng: random.Random):
    for _ in range(200):  # two or three letters, so palindromes are common
        letters = rng.choice(("ab", "abc"))
        yield ("".join(rng.choice(letters) for _ in range(rng.randint(1, 10))),)
