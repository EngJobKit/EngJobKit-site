"""Tests for Binary Search. Expected outputs come from solution.py, checked against brute(), a
linear scan.

There is no time-limited test: a scan of the largest allowed input (10,000 values) takes well
under a millisecond, so no fair limit separates O(n) from O(log n). The large cases check
correctness on long ranges instead."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([-4, 0, 3, 8, 12, 17], 12), "expect": 4},
    {"name": "Example 2", "args": ([-4, 0, 3, 8, 12, 17], 5), "expect": -1},
    {"name": "Example 3", "args": ([6], 6), "expect": 0},
]

# 10,000 distinct values from -9,999..9,999, sorted: about half of the range, so many values
# between them are absent.
BIG = sorted(random.Random(139).sample(range(-9999, 10_000), 10_000))
_present = set(BIG)
GAP = next(v for v in range(BIG[5000], 10_000) if v not in _present)  # absent, mid-range

HIDDEN = [
    {"name": "one element, absent", "args": ([6], 2), "expect": -1},
    {"name": "two elements, the first", "args": ([1, 9], 1), "expect": 0},
    {"name": "two elements, the second", "args": ([1, 9], 9), "expect": 1},
    {"name": "two elements, between", "args": ([1, 9], 5), "expect": -1},
    {"name": "target is the first", "args": ([2, 4, 6, 8, 10, 12, 14], 2), "expect": 0},
    {"name": "target is the last", "args": ([2, 4, 6, 8, 10, 12, 14], 14), "expect": 6},
    {"name": "smaller than everything", "args": ([2, 4, 6, 8, 10], -7), "expect": -1},
    {"name": "larger than everything", "args": ([2, 4, 6, 8, 10], 11), "expect": -1},
    {"name": "negatives", "args": ([-90, -45, -30, -12, -5], -12), "expect": 3},
    {"name": "even length, left middle", "args": ([1, 3, 5, 7, 9, 11], 5), "expect": 2},
    {"name": "extreme values", "args": ([-9999, 0, 9999], 9999), "expect": 2},
    {"name": "10,000 values, the last", "args": (BIG, BIG[-1]), "expect": 9999},
    {"name": "10,000 values, the first", "args": (BIG, BIG[0]), "expect": 0},
    {"name": "10,000 values, absent", "args": (BIG, GAP), "expect": -1},
]


def brute(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
    return -1


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = sorted(rng.sample(range(-30, 31), rng.randint(1, 12)))
        # Usually a value from the list, sometimes any value (often absent).
        target = rng.choice(nums) if rng.random() < 0.6 else rng.randint(-32, 32)
        yield (nums, target)
