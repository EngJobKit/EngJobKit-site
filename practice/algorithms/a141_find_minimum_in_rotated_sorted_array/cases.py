"""Tests for Find Minimum in Rotated Sorted Array. Expected outputs come from solution.py, checked
against brute(), Python's min().

There is no time-limited test: min() over the largest allowed input (5,000 values) takes a few
microseconds, so no fair limit separates O(n) from O(log n). The large cases check correctness on
long arrays rotated at different points instead."""

import random


def rotate(values: list[int], k: int) -> list[int]:
    """values with its last k elements moved to the front."""
    return values[len(values) - k :] + values[: len(values) - k]


SHOWN = [
    {"name": "Example 1", "args": ([5, 7, 9, 1, 3],), "expect": 1},
    {"name": "Example 2", "args": ([6, 8, 11, 14, 17, 2],), "expect": 2},
    {"name": "Example 3", "args": ([3, 6, 9, 12],), "expect": 3},
]

# 5,000 distinct sorted values from -5,000..5,000.
BIG = sorted(random.Random(141).sample(range(-5000, 5001), 5000))

HIDDEN = [
    {"name": "one element", "args": ([4],), "expect": 4},
    {"name": "two elements, rotated", "args": ([2, 1],), "expect": 1},
    {"name": "two elements, not rotated", "args": ([1, 2],), "expect": 1},
    {"name": "minimum at index 1", "args": ([9, -3, 0, 4],), "expect": -3},
    {"name": "minimum last", "args": ([2, 3, 4, 5, 6, 7, 1],), "expect": 1},
    {"name": "rotated halfway", "args": ([31, 42, 53, 64, 10, 20],), "expect": 10},
    {"name": "negatives", "args": ([-2, 0, 5, -8, -6],), "expect": -8},
    {"name": "extreme values", "args": ([5000, -5000],), "expect": -5000},
    {"name": "three elements, minimum in the middle", "args": ([8, 1, 4],), "expect": 1},
    {"name": "5,000 values, not rotated", "args": (BIG,), "expect": BIG[0]},
    {"name": "5,000 values, minimum at index 1", "args": (rotate(BIG, 1),), "expect": BIG[0]},
    {"name": "5,000 values, minimum last", "args": (rotate(BIG, 4999),), "expect": BIG[0]},
    {"name": "5,000 values, minimum inside", "args": (rotate(BIG, 1729),), "expect": BIG[0]},
]


def brute(nums):
    return min(nums)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 10)
        yield (rotate(sorted(rng.sample(range(-20, 21), n)), rng.randint(0, n)),)
