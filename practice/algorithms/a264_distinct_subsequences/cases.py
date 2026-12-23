"""Tests for Distinct Subsequences. Expected outputs come from solution.py, checked against
brute().

Every answer fits in 32 bits, as the statement promises. In "intermediate counts past 10^41" the
counts for a shorter prefix of t overflow even 64 bits, so Java and C++ solutions must let them
wrap. A memoized top-down solution recurses at most len(s) <= 1,000 calls deep, and the
time-limited tests have at most about 28,000 (i, j) states, so it passes in time."""

import random
import string
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": ("banana", "ban"), "expect": 3},
    {"name": "Example 2", "args": ("aaaa", "aa"), "expect": 6},
    {"name": "Example 3", "args": ("abc", "abcd"), "expect": 0},
    {"name": "Example 4", "args": ("dog", "god"), "expect": 0},
]


def text_and_subsequence(seed: int, n: int, m: int) -> tuple[str, str]:
    """A random n-letter s and a random m-letter subsequence t of it."""
    rng = random.Random(seed)
    s = "".join(rng.choice(string.ascii_lowercase) for _ in range(n))
    picked = sorted(rng.sample(range(n), n)[:m])
    return s, "".join(s[i] for i in picked)


def letters(seed: int, n: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(n))


LONG = letters(115, 1000)

HIDDEN = [
    {"name": "t equals s", "args": ("abc", "abc"), "expect": 1},
    {"name": "one letter, several copies", "args": ("xaxbxcx", "x"), "expect": 4},
    {"name": "no letter in common", "args": ("abc", "xyz"), "expect": 0},
    {"name": "one letter each, different", "args": ("a", "b"), "expect": 0},
    {"name": "repeated pairs", "args": ("ababab", "ab"), "expect": 6},
    {"name": "the last letter is missing", "args": ("aabbcc", "abd"), "expect": 0},
    {"name": "doubled letters", "args": ("rraabbiitt", "rabit"), "expect": 32},
    {"name": "16 a's, choose 8", "args": ("a" * 16, "a" * 8), "expect": 12870},
    {"name": "1,000 letters, t equals s", "args": (LONG, LONG), "expect": 1},
    {"name": "1,000 letters, t one letter", "args": (LONG, "e")},
    # Plain recursion adds 1 per way, and explores every dead end: none of these finish.
    {
        "name": "33 a's, choose 16",
        "args": ("a" * 33, "a" * 16),
        "expect": 1166803110,
        "limit_ms": 500,
    },
    {
        "name": "intermediate counts past 10^41",
        "args": ("a" * 25 + "b" + "a" * 974, "a" * 20 + "b"),
        "expect": 53130,
        "limit_ms": 500,
    },
    {
        "name": "500 random letters, two billion ways",
        "args": text_and_subsequence(766, 500, 56),
        "expect": 2124251136,
        "limit_ms": 500,
    },
]


def brute(s, t):
    """Try every set of len(t) positions in s (small inputs, or len(t) close to len(s))."""
    return sum(
        1
        for picked in combinations(range(len(s)), len(t))
        if all(s[p] == ch for p, ch in zip(picked, t, strict=True))
    )


def naive(s, t):
    """The plain recursion without a memo: skip s[i], or use it if it matches t[j]."""

    def count(i, j):
        if j == len(t):
            return 1
        if i == len(s):
            return 0
        result = count(i + 1, j)
        if s[i] == t[j]:
            result += count(i + 1, j + 1)
        return result

    return count(0, 0)


def random_cases(rng: random.Random):
    for _ in range(300):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 10)))
        t = "".join(rng.choice("abc") for _ in range(rng.randint(1, 4)))
        if rng.random() < 0.5 and len(s) >= 2:  # often make t a subsequence of s
            t = "".join(
                s[i] for i in sorted(rng.sample(range(len(s)), rng.randint(1, min(3, len(s)))))
            )
        yield s, t
