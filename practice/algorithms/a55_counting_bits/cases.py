"""Tests for Counting Bits. Expected outputs come from solution.py, checked against brute().

No test has a time limit: counting each number's bits separately takes at most 17 steps per number
here, too close to the O(n) solution for a limit to tell them apart. The larger inputs check
correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": (6,), "expect": [0, 1, 1, 2, 1, 2, 2]},
    {"name": "Example 2", "args": (0,), "expect": [0]},
    {"name": "Example 3", "args": (9,), "expect": [0, 1, 1, 2, 1, 2, 2, 3, 1, 2]},
]

HIDDEN = [
    {"name": "n = 1", "args": (1,), "expect": [0, 1]},
    {"name": "n = 2", "args": (2,), "expect": [0, 1, 1]},
    {"name": "all ones: 7", "args": (7,), "expect": [0, 1, 1, 2, 1, 2, 2, 3]},
    {"name": "a power of two: 8", "args": (8,), "expect": [0, 1, 1, 2, 1, 2, 2, 3, 1]},
    {
        "name": "one past a power of two: 17",
        "args": (17,),
        "expect": [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4, 1, 2],
    },
    {"name": "just below a power of two: 255", "args": (255,)},
    {"name": "a power of two: 256", "args": (256,)},
    {"name": "n = 1,000", "args": (1000,)},
    {"name": "n = 30,000", "args": (30_000,)},
]


def brute(n):
    """Count each number's bits from scratch."""
    counts = []
    for i in range(n + 1):
        ones = 0
        while i:
            ones += i & 1
            i >>= 1
        counts.append(ones)
    return counts


def random_cases(rng: random.Random):
    for n in range(70):
        yield (n,)
    for _ in range(30):
        yield (rng.randint(70, 3000),)
