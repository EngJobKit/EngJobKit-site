"""Tests for Permutation in String."""

import random
import string
from collections import Counter

SHOWN = [
    {"name": "Example 1", "args": ("tea", "seatbelt"), "expect": True},
    {"name": "Example 2", "args": ("noon", "onion"), "expect": False},
    {"name": "Example 3", "args": ("stop", "post"), "expect": True},
]


def hidden_at_end(m: int, n: int, seed: int) -> tuple[str, str]:
    """A random s1 of m letters, and an s2 of n letters that ends with a shuffled copy of s1, so a
    scan from the left finds it last."""
    rng = random.Random(seed)
    s1 = [rng.choice(string.ascii_lowercase) for _ in range(m)]
    tail = s1[:]
    rng.shuffle(tail)
    head = [rng.choice(string.ascii_lowercase) for _ in range(n - m)]
    return "".join(s1), "".join(head + tail)


def no_match(m: int, n: int, seed: int) -> tuple[str, str]:
    """Random s1 and s2: no window of s2 has s1's exact counts, so every window is checked."""
    rng = random.Random(seed)
    s1 = "".join(rng.choice(string.ascii_lowercase) for _ in range(m))
    s2 = "".join(rng.choice(string.ascii_lowercase) for _ in range(n))
    return s1, s2


HIDDEN = [
    {"name": "s1 longer than s2", "args": ("abcd", "abc"), "expect": False},
    {"name": "one letter, present", "args": ("z", "abcz"), "expect": True},
    {"name": "one letter, absent", "args": ("z", "abc"), "expect": False},
    {"name": "equal strings", "args": ("abc", "abc"), "expect": True},
    {"name": "match at the start", "args": ("ba", "abxxxx"), "expect": True},
    {"name": "match at the end", "args": ("cba", "xxxxxabc"), "expect": True},
    {"name": "right letters, wrong counts", "args": ("aab", "abbaxb"), "expect": False},
    {"name": "repeated letter", "args": ("aaa", "aabaaa"), "expect": True},
    {"name": "letters split by another", "args": ("ab", "acb"), "expect": False},
    {"name": "all one letter", "args": ("aaaa", "aaaaaaa"), "expect": True},
    {"name": "a spare copy must leave first", "args": ("abc", "aabbcab"), "expect": True},
    {
        "name": "8,000 letters, permutation at the end of 30,000",
        "args": hidden_at_end(8_000, 30_000, seed=116),
        "limit_ms": 500,
    },
    {
        "name": "8,000 letters, no permutation in 30,000",
        "args": no_match(8_000, 30_000, seed=1160),
        "limit_ms": 500,
    },
]


def brute(s1, s2):
    """Sort every window of length len(s1) and compare with sorted s1."""
    m = len(s1)
    target = sorted(s1)
    return any(sorted(s2[i : i + m]) == target for i in range(len(s2) - m + 1))


def naive(s1, s2):
    """The plausible O(n·m) approach: count every window from scratch."""
    m = len(s1)
    target = Counter(s1)
    return any(Counter(s2[i : i + m]) == target for i in range(len(s2) - m + 1))


def random_cases(rng: random.Random):
    for _ in range(300):
        alphabet = rng.choice(["ab", "abc", "abcd"])
        s1 = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 4)))
        s2 = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 10)))
        yield (s1, s2)
