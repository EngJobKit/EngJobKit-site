"""Tests for Longest Palindrome. Expected outputs come from solution.py, checked against
brute()."""

import random
import string
from collections import Counter
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": ("racecars",), "expect": 7},
    {"name": "Example 2", "args": ("Bob",), "expect": 1},
    {"name": "Example 3", "args": ("aaabbbcc",), "expect": 7},
]

LETTERS = string.ascii_uppercase + string.ascii_lowercase


def sorted_letters(n: int, seed: int, reverse: bool = False) -> str:
    """n random letters in sorted order. Pairing letters off by taking the last one and
    searching from the front for its partner scans almost the whole list every time."""
    rng = random.Random(seed)
    return "".join(sorted((rng.choice(LETTERS) for _ in range(n)), reverse=reverse))


HIDDEN = [
    {"name": "one letter", "args": ("a",), "expect": 1},
    {"name": "two equal letters", "args": ("aa",), "expect": 2},
    {"name": "two different letters", "args": ("ab",), "expect": 1},
    {"name": "upper and lower case differ", "args": ("Aa",), "expect": 1},
    {"name": "one letter, an odd number of times", "args": ("zzzzz",), "expect": 5},
    {"name": "every count even", "args": ("aabbcc",), "expect": 6},
    {"name": "every count 1", "args": ("abc",), "expect": 1},
    {"name": "three odd counts", "args": ("aaabbbccc",), "expect": 7},
    {"name": "upper and lower case mixed", "args": ("AAaaBb",), "expect": 5},
    {"name": "all 52 letters once", "args": (LETTERS,), "expect": 1},
    {"name": "all 52 letters twice", "args": (LETTERS * 2,), "expect": 104},
    {"name": "1,000 a's and a b", "args": ("a" * 1000 + "b",), "expect": 1001},
    {"name": "30,000 letters, a to z", "args": (sorted_letters(30_000, 79),), "limit_ms": 500},
    {
        "name": "30,000 letters, z to a",
        "args": (sorted_letters(30_001, 80, reverse=True),),
        "limit_ms": 500,
    },
]


def brute(s):
    """For short strings, try every subset of the letters: a subset can be arranged into a
    palindrome exactly when at most one letter has an odd count in it. Longer strings use the
    count formula (every letter, minus one copy of each odd-count letter, plus one middle)."""
    if len(s) <= 12:
        for size in range(len(s), 0, -1):
            for chosen in combinations(s, size):
                if sum(c % 2 for c in Counter(chosen).values()) <= 1:
                    return size
        return 0
    odd = sum(c % 2 for c in Counter(s).values())
    return len(s) - odd + (1 if odd else 0)


def naive(s):
    """The O(n²) approach the large tests must reject: take the last letter, search the rest
    (from the front) for a partner, and remove both when there is one."""
    rest = list(s)
    length = 0
    unpaired = False
    while rest:
        ch = rest.pop()
        if ch in rest:
            rest.remove(ch)
            length += 2
        else:
            unpaired = True
    return length + 1 if unpaired else length


def random_cases(rng: random.Random):
    for _ in range(300):
        alphabet = rng.choice(("ab", "abc", "aAbB", "abcde"))
        yield ("".join(rng.choice(alphabet) for _ in range(rng.randint(1, 10))),)
