"""Tests for Subarray Sum Equals K. Expected outputs come from solution.py, checked against
brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 1, 3, -1, 1], 3), "expect": 4},
    {"name": "Example 2", "args": ([1, 1, 1, 1], 2), "expect": 3},
    {"name": "Example 3", "args": ([0, 0], 0), "expect": 3},
]


def small_values(n: int, seed: int) -> list[int]:
    """n values from -9 to 9: the running total wanders, so many prefixes are distinct."""
    rng = random.Random(seed)
    return [rng.randint(-9, 9) for _ in range(n)]


def wide_values(n: int, seed: int) -> list[int]:
    """n values from -99 to 99 with a slight upward drift, so the running totals spread out over
    thousands of values and matches are rare."""
    rng = random.Random(seed)
    return [rng.randint(-95, 99) for _ in range(n)]


HIDDEN = [
    {"name": "one element equal to k", "args": ([5], 5), "expect": 1},
    {"name": "one element, no match", "args": ([5], 3), "expect": 0},
    {"name": "the whole array", "args": ([1, 2, 3], 6), "expect": 1},
    {"name": "no subarray", "args": ([1, 2, 3], 7), "expect": 0},
    {"name": "starts at index 0 only", "args": ([3, 4], 3), "expect": 1},
    {"name": "k = 0 with zeros", "args": ([0, 0, 0], 0), "expect": 6},
    {"name": "cancelling pairs, k = 0", "args": ([3, -3, 3, -3], 0), "expect": 4},
    {"name": "negative k", "args": ([-1, -2, 3, -3], -3), "expect": 3},
    {"name": "negatives break a sliding window", "args": ([1, -1, 1, 1], 2), "expect": 2},
    {"name": "mixed signs", "args": ([4, -2, 1, 1, -3, 5], 2), "expect": 4},
    {"name": "extreme values", "args": ([1000, -1000, 1000], 1000), "expect": 3},
    {"name": "k out of reach", "args": ([1000, 1000, 1000], 10_000_000), "expect": 0},
    {"name": "every element equals k", "args": ([2] * 8, 2), "expect": 8},
    {"name": "20,000 small values, k = 7", "args": (small_values(20_000, 103), 7), "limit_ms": 500},
    {
        "name": "20,000 wider values, k = 150",
        "args": (wide_values(20_000, 104), 150),
        "limit_ms": 500,
    },
]


def brute(nums, k):
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total == k:
                count += 1
    return count


def naive(nums, k):
    """The O(n²) approach the large tests must reject: running totals, but the matching earlier
    totals are counted by scanning a list (in C, with list.count) instead of a dict."""
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return sum(prefix[:i].count(prefix[i] - k) for i in range(1, len(prefix)))


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = [rng.randint(-3, 3) for _ in range(rng.randint(1, 12))]
        yield (nums, rng.randint(-4, 4))
