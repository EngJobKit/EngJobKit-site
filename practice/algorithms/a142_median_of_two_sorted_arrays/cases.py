"""Tests for Median of Two Sorted Arrays. Expected outputs come from solution.py, checked against
brute(), which sorts all the values together. checker.py accepts answers within 1e-5.

There is no time-limited test: merging the largest allowed input (2,000 values) takes
microseconds, so no fair limit separates O(m + n) from O(log(m + n)). The large cases check
correctness at full size instead."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 6, 9], [4, 11]), "expect": 6.0},
    {"name": "Example 2", "args": ([1, 5], [4, 8]), "expect": 4.5},
    {"name": "Example 3", "args": ([], [3, 7]), "expect": 5.0},
]


def sorted_values(n: int, seed: int, low: int = -(10**6), high: int = 10**6) -> list[int]:
    rng = random.Random(seed)
    return sorted(rng.randint(low, high) for _ in range(n))


HIDDEN = [
    {"name": "second array empty, one value", "args": ([5], []), "expect": 5.0},
    {"name": "one value each", "args": ([1], [2]), "expect": 1.5},
    {"name": "first entirely below second", "args": ([1, 2, 3], [4, 5, 6]), "expect": 3.5},
    {"name": "second entirely below first", "args": ([10, 20, 30, 40], [1, 2]), "expect": 15.0},
    {"name": "all equal", "args": ([1, 1, 1], [1, 1]), "expect": 1.0},
    {"name": "negatives", "args": ([-5, -3, -1], [-4, -2]), "expect": -3.0},
    {"name": "very different sizes", "args": ([5], [1, 2, 3, 4, 6, 7, 8]), "expect": 4.5},
    {"name": "interleaved", "args": ([1, 3, 5, 7], [2, 4, 6, 8]), "expect": 4.5},
    {
        "name": "middle values in different arrays",
        "args": ([11, 16, 17, 24], [3, 4, 10, 15, 20, 29]),
    },
    {"name": "extremes", "args": ([-(10**6), 10**6], [-(10**6), 10**6]), "expect": 0.0},
    {"name": "largest values, odd count", "args": ([10**6, 10**6], [10**6]), "expect": 10**6},
    {"name": "1,000 and 1,000 values", "args": (sorted_values(1000, 1), sorted_values(1000, 2))},
    {"name": "1,000 values and one", "args": (sorted_values(1000, 3), [10**6])},
    {"name": "1,000 values and none", "args": (sorted_values(1000, 4), [])},
]


def brute(nums1, nums2):
    merged = sorted(nums1 + nums2)
    t = len(merged)
    if t % 2 == 1:
        return float(merged[t // 2])
    return (merged[t // 2 - 1] + merged[t // 2]) / 2


def random_cases(rng: random.Random):
    for _ in range(400):
        m, n = rng.randint(0, 8), rng.randint(0, 8)
        if m + n == 0:
            m = 1
        # A small value range makes ties across the arrays common.
        yield (
            sorted(rng.randint(-15, 15) for _ in range(m)),
            sorted(rng.randint(-15, 15) for _ in range(n)),
        )
