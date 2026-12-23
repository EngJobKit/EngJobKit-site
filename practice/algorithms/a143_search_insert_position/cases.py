"""Tests for Search Insert Position. Expected outputs come from solution.py, checked against
brute(), a linear scan.

There is no time-limited test: a scan of the largest allowed input (10,000 values) takes well
under a millisecond, so no fair limit separates O(n) from O(log n). The large cases check
correctness on long ranges instead."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 5, 8, 13], 8), "expect": 2},
    {"name": "Example 2", "args": ([2, 5, 8, 13], 10), "expect": 3},
    {"name": "Example 3", "args": ([2, 5, 8, 13], 20), "expect": 4},
]

# 10,000 distinct sorted values from -10,000..9,999, about half of the range, so many values
# between them are absent, and 10,000 is past the end.
BIG = sorted(random.Random(143).sample(range(-10_000, 10_000), 10_000))
_present = set(BIG)
GAP = next(v for v in range(BIG[6000], 10_000) if v not in _present)  # absent, mid-range

HIDDEN = [
    {"name": "smaller than everything", "args": ([2, 5, 8, 13], 1), "expect": 0},
    {"name": "equal to the first", "args": ([2, 5, 8, 13], 2), "expect": 0},
    {"name": "equal to the last", "args": ([2, 5, 8, 13], 13), "expect": 3},
    {"name": "between the first two", "args": ([2, 5, 8, 13], 3), "expect": 1},
    {"name": "one element, smaller", "args": ([4], 3), "expect": 0},
    {"name": "one element, equal", "args": ([4], 4), "expect": 0},
    {"name": "one element, larger", "args": ([4], 5), "expect": 1},
    {"name": "two elements, between", "args": ([1, 3], 2), "expect": 1},
    {"name": "two elements, the second", "args": ([1, 3], 3), "expect": 1},
    {"name": "negatives", "args": ([-9, -6, -2, 0, 4], -5), "expect": 2},
    {"name": "extremes", "args": ([-10_000, 10_000], 10_000), "expect": 1},
    {"name": "10,000 values, absent", "args": (BIG, GAP)},
    {"name": "10,000 values, past the end", "args": (BIG, 10_000), "expect": 10_000},
    {"name": "10,000 values, the first", "args": (BIG, BIG[0]), "expect": 0},
]


def brute(nums, target):
    for i, x in enumerate(nums):
        if x >= target:
            return i
    return len(nums)


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = sorted(rng.sample(range(-30, 31), rng.randint(1, 12)))
        target = rng.choice(nums) if rng.random() < 0.4 else rng.randint(-33, 33)
        yield (nums, target)
