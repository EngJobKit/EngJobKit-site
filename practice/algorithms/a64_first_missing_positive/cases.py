"""Tests for First Missing Positive. The time limit rejects trying 1, 2, 3, ... with `x in nums`,
which is O(n²). It can't reject sorting (O(n log n), but fast) or a hash set (O(n) extra
memory, which tests can't measure); the statement and explanation say so."""

import random


def junk_then_values(junk: int, k: int, seed: int) -> list[int]:
    """Zeros first, then 1..k shuffled, so the answer is k + 1. Each `x in nums` scans past
    every zero before it finds x: about k * (junk + k / 2) comparisons."""
    values = list(range(1, k + 1))
    random.Random(seed).shuffle(values)
    return [0] * junk + values


SHOWN = [
    {"name": "Example 1", "args": ([2, 3, -1, 1],), "expect": 4},
    {"name": "Example 2", "args": ([5, 9, 6],), "expect": 1},
    {"name": "Example 3", "args": ([4, 1, 2, 7, 2],), "expect": 3},
]

HIDDEN = [
    {"name": "just 1", "args": ([1],), "expect": 2},
    {"name": "just 2", "args": ([2],), "expect": 1},
    {"name": "just a negative", "args": ([-5],), "expect": 1},
    {"name": "just zero", "args": ([0],), "expect": 1},
    {"name": "exactly 1 to n", "args": ([1, 2, 3, 4, 5],), "expect": 6},
    {"name": "1 to n, reversed", "args": ([5, 4, 3, 2, 1],), "expect": 6},
    {"name": "two equal ones", "args": ([1, 1],), "expect": 2},
    {"name": "duplicates, 1 missing", "args": ([2, 2, 3, 3],), "expect": 1},
    {"name": "duplicates fill 1 to 3", "args": ([3, 1, 3, 2],), "expect": 4},
    {"name": "values above n", "args": ([100, 200, 1],), "expect": 2},
    {"name": "no small values", "args": ([7, 8, 9, 11, 12],), "expect": 1},
    {"name": "gap in the middle", "args": ([1, 2, 4, 5, 3, 7],), "expect": 6},
    {"name": "int extremes", "args": ([-(2**31 - 1), 2**31 - 1, 1],), "expect": 2},
    {"name": "16,000 values in one long cycle", "args": (list(range(2, 16_001)) + [1],)},
    {
        "name": "25,000 zeros, then 1 to 8,000 shuffled",
        "args": (junk_then_values(25_000, 8_000, seed=64),),
        "expect": 8_001,
        "limit_ms": 500,
    },
]


def brute(nums):
    present = set(nums)
    x = 1
    while x in present:
        x += 1
    return x


def naive(nums):
    """The O(n²) approach the time limit rejects: try 1, 2, 3, ... with `in`, a scan that runs
    in C."""
    x = 1
    while x in nums:
        x += 1
    return x


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(1, 10)
        top = rng.choice([3, n + 2, 15])
        yield ([rng.randint(-3, top) for _ in range(n)],)
