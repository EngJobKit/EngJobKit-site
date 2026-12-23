"""Tests for N-th Tribonacci Number. Expected outputs come from solution.py, checked against
brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": (5,), "expect": 7},
    {"name": "Example 2", "args": (0,), "expect": 0},
    {"name": "Example 3", "args": (10,), "expect": 149},
]

HIDDEN = [
    {"name": "n = 1", "args": (1,), "expect": 1},
    {"name": "n = 2", "args": (2,), "expect": 1},
    {"name": "first computed value", "args": (3,), "expect": 2},
    {"name": "n = 4", "args": (4,), "expect": 4},
    {"name": "n = 12", "args": (12,), "expect": 504},
    {"name": "n = 20", "args": (20,), "expect": 66012},
    {"name": "n = 24", "args": (24,)},
    # Plain recursion makes about 1.84^n calls: tens of millions at n = 30, billions at n = 37.
    {"name": "n = 30", "args": (30,), "expect": 29_249_425, "limit_ms": 500},
    {"name": "n = 37, the largest", "args": (37,), "expect": 2_082_876_103, "limit_ms": 500},
]


def brute(n):
    """Build the whole list from the definition."""
    t = [0, 1, 1]
    while len(t) <= n:
        t.append(t[-1] + t[-2] + t[-3])
    return t[n]


def naive(n):
    """The definition as plain recursion, without a memo: exponential."""
    if n < 3:
        return [0, 1, 1][n]
    return naive(n - 1) + naive(n - 2) + naive(n - 3)


def random_cases(rng: random.Random):
    # The whole input range is small enough to check every n.
    for n in range(38):
        yield (n,)
