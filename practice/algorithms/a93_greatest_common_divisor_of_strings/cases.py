"""Tests for Greatest Common Divisor of Strings. Expected outputs come from solution.py, checked
against brute(). The strings are at most 1,000 letters, so no time limit can tell the brute force
from the one-line check: these tests check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("XYXYXY", "XYXY"), "expect": "XY"},
    {"name": "Example 2", "args": ("HOPHOPHOPHOP", "HOPHOP"), "expect": "HOPHOP"},
    {"name": "Example 3", "args": ("ABAB", "ABA"), "expect": ""},
]

HIDDEN = [
    {"name": "identical strings", "args": ("ABC", "ABC"), "expect": "ABC"},
    {"name": "one letter each, the same", "args": ("A", "A"), "expect": "A"},
    {"name": "one letter each, different", "args": ("A", "B"), "expect": ""},
    {"name": "str2 divides str1", "args": ("AAAA", "AA"), "expect": "AA"},
    {"name": "str1 is the shorter one", "args": ("KL", "KLKLKL"), "expect": "KL"},
    {"name": "coprime lengths of one letter", "args": ("AAAAA", "AAA"), "expect": "A"},
    {"name": "same letters, shifted", "args": ("ABAB", "BABA"), "expect": ""},
    {"name": "prefix but not a divisor", "args": ("ABCABCD", "ABC"), "expect": ""},
    {"name": "lengths share a divisor, strings don't", "args": ("ABCDEF", "ABC"), "expect": ""},
    {"name": "same length, last letter differs", "args": ("ABCD", "ABCE"), "expect": ""},
    {"name": "block of four, lengths 12 and 8", "args": ("WXYZ" * 3, "WXYZ" * 2), "expect": "WXYZ"},
    {
        "name": "1,000 and 700 letters",
        "args": ("AB" * 500, "AB" * 350),
        "expect": "AB" * 50,
    },
    {"name": "1,000 letters, mismatch at the very end", "args": ("AB" * 499 + "AC", "AB" * 300)},
    {"name": "997 and 991 copies of one letter", "args": ("Q" * 997, "Q" * 991), "expect": "Q"},
]


def brute(str1, str2):
    """Try every prefix of str1, longest first, and return the first that divides both."""
    for k in range(min(len(str1), len(str2)), 0, -1):
        block = str1[:k]
        if len(str1) % k or len(str2) % k:
            continue
        if block * (len(str1) // k) == str1 and block * (len(str2) // k) == str2:
            return block
    return ""


def random_cases(rng: random.Random):
    for _ in range(250):
        block = "".join(rng.choice("AB") for _ in range(rng.randint(1, 3)))
        str1 = block * rng.randint(1, 6)
        str2 = block * rng.randint(1, 6)
        if rng.random() < 0.3:  # spoil one letter of one string
            chars = list(rng.choice([str1, str2]))
            chars[rng.randrange(len(chars))] = rng.choice("ABC")
            spoiled = "".join(chars)
            str1, str2 = (spoiled, str2) if rng.random() < 0.5 else (str1, spoiled)
        yield (str1, str2)
