"""Tests for Bitwise AND of Numbers Range. Expected outputs come from solution.py, checked against
brute(), which ANDs every number in the range, so every test without a time limit keeps the range
small.

The time-limited tests are ranges of tens of millions to a billion numbers whose AND is not 0, so
ANDing every number fails them even when it stops as soon as the result reaches 0 (naive())."""

import random

INT_MAX = 2**31 - 1

SHOWN = [
    {"name": "Example 1", "args": (12, 15), "expect": 12},
    {"name": "Example 2", "args": (9, 12), "expect": 8},
    {"name": "Example 3", "args": (7, 8), "expect": 0},
]

HIDDEN = [
    {"name": "left equals right", "args": (6, 6), "expect": 6},
    {"name": "zero alone", "args": (0, 0), "expect": 0},
    {"name": "the largest number alone", "args": (INT_MAX, INT_MAX), "expect": INT_MAX},
    {"name": "starts at 0", "args": (0, 1000), "expect": 0},
    {"name": "crosses a power of two", "args": (1, 2), "expect": 0},
    {"name": "three numbers", "args": (5, 7), "expect": 4},
    {"name": "differ from bit 2 down", "args": (26, 30), "expect": 24},
    {"name": "a power of two up to just below the next", "args": (1024, 2047), "expect": 1024},
    {"name": "an aligned block of 64", "args": (1_000_000, 1_000_063), "expect": 1_000_000},
    {"name": "the two largest numbers", "args": (INT_MAX - 1, INT_MAX), "expect": INT_MAX - 1},
    {"name": "2^30 up to 2^30 + 1000", "args": (2**30, 2**30 + 1000), "expect": 2**30},
    {
        "name": "a billion numbers: 2^30 to 2^31 - 1",
        "args": (2**30, INT_MAX),
        "expect": 2**30,
        "limit_ms": 500,
    },
    {
        "name": "65 million numbers sharing 4 high bits",
        "args": (1_234_567_890, 1_300_000_000),
        "expect": 1_207_959_552,
        "limit_ms": 500,
    },
]


def brute(left, right):
    """AND every number in the range."""
    result = left
    for x in range(left + 1, right + 1):
        result &= x
    return result


def naive(left, right):
    """AND every number, stopping early once the result is 0."""
    result = left
    for x in range(left + 1, right + 1):
        result &= x
        if result == 0:
            break
    return result


def random_cases(rng: random.Random):
    for _ in range(80):
        left = rng.randint(0, 300)
        yield (left, left + rng.randint(0, 300))
    for _ in range(60):
        left = rng.randint(0, INT_MAX - 600)
        yield (left, left + rng.randint(0, 600))
    for _ in range(60):
        # Ranges around a power of two, where the AND drops to the shared prefix or to 0.
        p = 1 << rng.randint(1, 30)
        left = max(0, p - rng.randint(0, 40))
        yield (left, min(INT_MAX, p + rng.randint(0, 40)))
