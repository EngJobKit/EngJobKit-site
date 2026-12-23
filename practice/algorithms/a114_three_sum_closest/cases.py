"""Tests for 3Sum Closest. Expected outputs come from solution.py, checked against brute().

Every input has exactly one closest sum. The large inputs use multiples of 3 with a target one
more than a multiple of 3: no total hits the target (so no early exit), and the distances to the
totals below it (1, 4, 7, ...) and above it (2, 5, 8, ...) never tie."""

import random
from itertools import combinations


def threes(n: int, low: int, high: int, seed: int) -> list[int]:
    """n multiples of 3 between low and high."""
    rng = random.Random(seed)
    return [3 * rng.randint(low // 3, high // 3) for _ in range(n)]


def closest_sums(nums: list[int], target: int) -> set[int]:
    totals = {sum(c) for c in combinations(nums, 3)}
    gap = min(abs(t - target) for t in totals)
    return {t for t in totals if abs(t - target) == gap}


SHOWN = [
    {"name": "Example 1", "args": ([-3, 5, 1, 8, -6], 4), "expect": 3},
    {"name": "Example 2", "args": ([4, 0, 7, 2], 13), "expect": 13},
    {"name": "Example 3", "args": ([1, 1, 1], -5), "expect": 3},
]

HIDDEN = [
    {"name": "three numbers, exact", "args": ([1, 2, 3], 6), "expect": 6},
    {"name": "three equal numbers", "args": ([2, 2, 2], 7), "expect": 6},
    {"name": "target above every sum", "args": ([1, 2, 3, 4], 100), "expect": 9},
    {"name": "target below every sum", "args": ([5, 6, 7, 8], -100), "expect": 18},
    {"name": "negative target", "args": ([-4, -1, 2, 7, -8], -10), "expect": -10},
    {"name": "closest from above", "args": ([0, 3, 9, 12], 14), "expect": 15},
    {"name": "closest from below", "args": ([0, 3, 9, 12], 13), "expect": 12},
    {"name": "repeated values", "args": ([1, 1, 1, 1, 50], 4), "expect": 3},
    {"name": "uses both ends", "args": ([-1000, 1, 2, 3, 1000], 1), "expect": 1},
    {"name": "extreme values", "args": ([1000, 1000, 1000, -1000], 10_000), "expect": 3000},
    {"name": "500 multiples of 3", "args": (threes(500, -999, 999, 114), 301), "limit_ms": 500},
    {"name": "500 small multiples of 3", "args": (threes(500, -30, 30, 115), 22), "limit_ms": 500},
]


def brute(nums, target):
    best = nums[0] + nums[1] + nums[2]
    for a, b, c in combinations(nums, 3):
        if abs(a + b + c - target) < abs(best - target):
            best = a + b + c
    return best


def naive(nums, target):
    """The O(n³) approach the large tests reject, at built-in speed."""
    return sum(min(combinations(nums, 3), key=lambda c: abs(sum(c) - target)))


def random_cases(rng: random.Random):
    count = 0
    while count < 300:
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(3, 9))]
        target = rng.randint(-35, 35)
        if len(closest_sums(nums, target)) == 1:  # skip inputs where two sums tie
            count += 1
            yield (nums, target)
