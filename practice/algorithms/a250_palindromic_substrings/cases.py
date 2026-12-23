"""Tests for Palindromic Substrings. Expected outputs come from solution.py, checked against
brute()."""

import random
import string

SHOWN = [
    {"name": "Example 1", "args": ("tool",), "expect": 5},
    {"name": "Example 2", "args": ("level",), "expect": 7},
    {"name": "Example 3", "args": ("aaaa",), "expect": 10},
]


def letters(n: int, alphabet: str, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(alphabet) for _ in range(n))


HIDDEN = [
    {"name": "one letter", "args": ("z",), "expect": 1},
    {"name": "two different letters", "args": ("ab",), "expect": 2},
    {"name": "two equal letters", "args": ("qq",), "expect": 3},
    {"name": "no palindrome longer than one", "args": ("abcdefg",), "expect": 7},
    {"name": "whole string, even length", "args": ("abccba",), "expect": 9},
    {"name": "odd and even centers", "args": ("abaab",)},
    {"name": "alternating letters", "args": ("ababababab",)},
    {"name": "palindrome at the end", "args": ("xyzracecar",)},
    {"name": "2,500 copies of one letter", "args": ("m" * 2500,), "expect": 3_126_250},
    # Checking every substring is O(n^3): seconds for 2,500 letters, even with slicing in C.
    # The O(n^2) table and the expansion around centers both pass.
    {
        "name": "2,500 random letters",
        "args": (letters(2500, string.ascii_lowercase, 250),),
        "limit_ms": 1000,
    },
    {
        "name": "2,500 letters from {a, b}",
        "args": (letters(2500, "ab", 2500),),
        "limit_ms": 1000,
    },
]


def brute(s):
    """Every substring, compared with its reverse: O(n^3). It is also the slow approach the
    2,500-letter tests reject."""
    count = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i : j + 1]
            if sub == sub[::-1]:
                count += 1
    return count


def random_cases(rng: random.Random):
    for _ in range(300):
        alphabet = rng.choice(["a", "ab", "abc", "xyz", string.ascii_lowercase])
        yield ("".join(rng.choice(alphabet) for _ in range(rng.randint(1, 14))),)
