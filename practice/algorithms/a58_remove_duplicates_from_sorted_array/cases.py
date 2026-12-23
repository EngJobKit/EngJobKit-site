"""Tests for Remove Duplicates from Sorted Array. The method compacts nums in place, so the test
reads nums afterwards ("check": "arg0" in problem.json). Only its first k elements count, so
checker.py recomputes them from the arguments.

No time limit: deleting each duplicate with `del nums[i]` is O(n²), but the shifting runs in C
and finishes inside any limit at sizes these tests can hold, so the large inputs check
correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 3, 5],), "expect": [3, 5, 5]},
    {
        "name": "Example 2",
        "args": ([-2, -2, 0, 1, 1, 1, 4, 4],),
        "expect": [-2, 0, 1, 4, 1, 1, 4, 4],
    },
    {"name": "Example 3", "args": ([2, 4, 8],), "expect": [2, 4, 8]},
]

HIDDEN = [
    {"name": "one element", "args": ([5],)},
    {"name": "two equal", "args": ([4, 4],)},
    {"name": "two different", "args": ([4, 5],)},
    {"name": "all equal", "args": ([7, 7, 7, 7, 7],)},
    {"name": "no duplicates", "args": ([1, 2, 3, 4, 5, 6],)},
    {"name": "duplicates at the start", "args": ([0, 0, 0, 1, 2],)},
    {"name": "duplicates at the end", "args": ([1, 2, 3, 3, 3],)},
    {"name": "negative values", "args": ([-5, -5, -3, -3, -3, 0],)},
    {"name": "long runs", "args": ([1] * 5 + [2] + [3] * 6,)},
    {"name": "largest values", "args": ([-(10**4), -(10**4), 0, 10**4, 10**4],)},
    {
        "name": "20,000 values from 0 to 999",
        "args": (
            sorted(rng.randint(0, 999) for rng in [random.Random(58)] for _ in range(20_000)),
        ),
    },
    {"name": "10,000 distinct values", "args": (list(range(-5000, 5000)),)},
]


def brute(nums):
    """One valid answer: the distinct values, then padding to the original length."""
    unique = sorted(set(nums))
    return unique + nums[len(unique) :]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield (sorted(rng.randint(-3, 3) for _ in range(rng.randint(1, 10))),)
