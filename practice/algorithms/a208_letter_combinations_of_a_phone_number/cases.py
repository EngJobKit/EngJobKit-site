"""Tests for Letter Combinations of a Phone Number. The strings may come back in any order
("compare": "unordered" in problem.json).

There is no time limit: with at most four digits there are at most 256 strings, and any correct
approach finishes at once, so the tests check correctness only."""

import random
from itertools import product

KEYS = ("", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")

SHOWN = [
    {
        "name": "Example 1",
        "args": ("43",),
        "expect": ["gd", "ge", "gf", "hd", "he", "hf", "id", "ie", "if"],
    },
    {"name": "Example 2", "args": ("7",), "expect": ["p", "q", "r", "s"]},
    {"name": "Example 3", "args": ("",), "expect": []},
]

HIDDEN = [
    {"name": "the 2 key", "args": ("2",), "expect": ["a", "b", "c"]},
    {"name": "the 9 key", "args": ("9",), "expect": ["w", "x", "y", "z"]},
    {"name": "the same digit twice", "args": ("22",)},
    {"name": "two four-letter keys", "args": ("79",)},
    {"name": "two three-letter keys", "args": ("86",)},
    {"name": "three digits", "args": ("234",)},
    {"name": "four digits, mixed keys", "args": ("5678",)},
    {"name": "four equal digits", "args": ("2222",)},
    {"name": "four four-letter keys, 256 strings", "args": ("9797",)},
    {"name": "decreasing digits", "args": ("9853",)},
]


def brute(digits):
    """Every choice of one letter per digit, from the standard library."""
    if not digits:
        return []
    return ["".join(letters) for letters in product(*(KEYS[int(d)] for d in digits))]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield ("".join(rng.choice("23456789") for _ in range(rng.randint(0, 4))),)
