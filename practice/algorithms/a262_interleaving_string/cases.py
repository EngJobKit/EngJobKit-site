"""Tests for Interleaving String. Expected outputs come from solution.py, checked against brute().

The time-limited tests are built from long runs of "a", where both strings match the next letter
at almost every step. A plain recursion that tries s1 first explores about 2^50 to 2^99 paths
before it reaches the letter that decides, and the letter counts agree, so counting letters
first doesn't help either."""

import random
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": ("abc", "xy", "axbyc"), "expect": True},
    {"name": "Example 2", "args": ("aab", "aac", "aacaab"), "expect": True},
    {"name": "Example 3", "args": ("ab", "cd", "adcb"), "expect": False},
    {"name": "Example 4", "args": ("", "q", "q"), "expect": True},
]

HIDDEN = [
    {"name": "all empty", "args": ("", "", ""), "expect": True},
    {"name": "s3 longer than both together", "args": ("ab", "c", "abcd"), "expect": False},
    {"name": "s3 shorter than both together", "args": ("ab", "cd", "abc"), "expect": False},
    {"name": "s2 empty, s3 differs", "args": ("abc", "", "abd"), "expect": False},
    {"name": "s1 empty, s3 equals s2", "args": ("", "xyz", "xyz"), "expect": True},
    {"name": "one string after the other", "args": ("abc", "def", "defabc"), "expect": True},
    {"name": "two copies, letter by letter", "args": ("ab", "ab", "aabb"), "expect": True},
    {"name": "right letters, broken order", "args": ("abc", "abc", "abcbac"), "expect": False},
    {"name": "taking s1 first is a trap", "args": ("aaxb", "aay", "aayaaxb"), "expect": True},
    {"name": "two identical strings", "args": ("ab", "ab", "abab"), "expect": True},
    {"name": "taking s1 too early fails", "args": ("aabc", "abad", "aabadabc"), "expect": True},
    {"name": "seven letters each", "args": ("baabcab", "abbacba", "abbaabcabacbab")},
    # Plain recursion explores exponentially many ways through the runs of "a".
    {
        "name": "100 + 100 letters, false",
        "args": ("a" * 99 + "b", "a" * 99 + "c", "a" * 99 + "bc" + "a" * 99),
        "expect": False,
        "limit_ms": 500,
    },
    {
        "name": "100 + 100 letters, true",
        "args": (
            "a" * 50 + "c" + "a" * 49,
            "a" * 50 + "b" + "a" * 49,
            "a" * 50 + "b" + "a" * 50 + "c" + "a" * 98,
        ),
        "expect": True,
        "limit_ms": 500,
    },
]


def brute(s1, s2, s3):
    """Try every choice of which positions of s3 spell s1 (small inputs only)."""
    if len(s1) + len(s2) != len(s3):
        return False
    for picked in combinations(range(len(s3)), len(s1)):
        chosen = set(picked)
        rest = "".join(ch for k, ch in enumerate(s3) if k not in chosen)
        if "".join(s3[k] for k in picked) == s1 and rest == s2:
            return True
    return False


def naive(s1, s2, s3):
    """The plain recursion without a memo: take the next letter from s1, or else from s2."""
    if len(s1) + len(s2) != len(s3):
        return False

    def can(i, j):
        if i == len(s1) and j == len(s2):
            return True
        k = i + j
        if i < len(s1) and s1[i] == s3[k] and can(i + 1, j):
            return True
        return j < len(s2) and s2[j] == s3[k] and can(i, j + 1)

    return can(0, 0)


def interleave(rng: random.Random, s1: str, s2: str) -> str:
    """A random interleaving of s1 and s2."""
    picks = sorted(rng.sample(range(len(s1) + len(s2)), len(s1)))
    out, i, j = [], 0, 0
    for k in range(len(s1) + len(s2)):
        if i < len(picks) and picks[i] == k:
            out.append(s1[i])
            i += 1
        else:
            out.append(s2[j])
            j += 1
    return "".join(out)


def random_cases(rng: random.Random):
    for _ in range(300):
        s1 = "".join(rng.choice("ab") for _ in range(rng.randint(0, 6)))
        s2 = "".join(rng.choice("ab") for _ in range(rng.randint(0, 6)))
        s3 = interleave(rng, s1, s2)
        if rng.random() < 0.5 and s3:  # often break it by changing a letter
            k = rng.randrange(len(s3))
            s3 = s3[:k] + rng.choice("ab") + s3[k + 1 :]
        yield s1, s2, s3
