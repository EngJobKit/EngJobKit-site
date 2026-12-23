"""Tests for Find All Anagrams in a String. The answer's order doesn't matter
("compare": "unordered")."""

import random
import string
from collections import Counter

SHOWN = [
    {"name": "Example 1", "args": ("torrotor", "rot"), "expect": [0, 3, 5]},
    {"name": "Example 2", "args": ("aaaa", "aa"), "expect": [0, 1, 2]},
    {"name": "Example 3", "args": ("abc", "abcd"), "expect": []},
]


def two_letters(n: int, m: int, seed: int) -> tuple[str, str]:
    """Random a's and b's, and a p with m / 2 of each: a few hundred windows match."""
    rng = random.Random(seed)
    s = "".join(rng.choice("ab") for _ in range(n))
    return s, "a" * (m // 2) + "b" * (m - m // 2)


def at_both_ends(n: int, m: int, seed: int) -> tuple[str, str]:
    """A random p, and an s that starts and ends with shuffled copies of it, random in between."""
    rng = random.Random(seed)
    p = [rng.choice(string.ascii_lowercase) for _ in range(m)]
    first, last = p[:], p[:]
    rng.shuffle(first)
    rng.shuffle(last)
    middle = [rng.choice(string.ascii_lowercase) for _ in range(n - 2 * m)]
    return "".join(first + middle + last), "".join(p)


HIDDEN = [
    {"name": "one letter, matches", "args": ("a", "a"), "expect": [0]},
    {"name": "one letter, no match", "args": ("a", "b"), "expect": []},
    {"name": "s equals p", "args": ("listen", "listen"), "expect": [0]},
    {"name": "s is p rearranged", "args": ("silent", "listen"), "expect": [0]},
    {"name": "both orders of two letters", "args": ("abab", "ab"), "expect": [0, 1, 2]},
    {"name": "right length, wrong counts", "args": ("aab", "ab"), "expect": [1]},
    {"name": "same letters, wrong counts", "args": ("abbabb", "aab"), "expect": []},
    {"name": "repeated letter in p", "args": ("baabaab", "aab"), "expect": [0, 1, 2, 3, 4]},
    {"name": "match at the end only", "args": ("xyzxyzcba", "abc"), "expect": [6]},
    {"name": "letters p lacks in between", "args": ("abzab", "ab"), "expect": [0, 3]},
    {"name": "longer example", "args": ("bcaxacbbacabcz", "abc")},
    {
        "name": "30,000 letters, p of 8,000 a's and b's",
        "args": two_letters(30_000, 8_000, seed=124),
        "limit_ms": 500,
    },
    {
        "name": "30,000 letters, anagrams at both ends",
        "args": at_both_ends(30_000, 8_000, seed=1240),
        "limit_ms": 500,
    },
]


def brute(s, p):
    """Sort every window of length len(p) and compare with sorted p."""
    m = len(p)
    target = sorted(p)
    return [i for i in range(len(s) - m + 1) if sorted(s[i : i + m]) == target]


def naive(s, p):
    """The plausible O(n·m) approach: count every window from scratch."""
    m = len(p)
    target = Counter(p)
    return [i for i in range(len(s) - m + 1) if Counter(s[i : i + m]) == target]


def random_cases(rng: random.Random):
    for _ in range(300):
        alphabet = rng.choice(["ab", "abc"])
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 12)))
        p = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 4)))
        yield (s, p)
