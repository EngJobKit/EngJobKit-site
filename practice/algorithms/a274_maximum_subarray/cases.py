"""Tests for Maximum Subarray. Expected outputs come from solution.py, checked against brute()."""

import random
from itertools import accumulate

SHOWN = [
    {"name": "Example 1", "args": ([3, -4, 2, 5, -1, 4, -7, 2],), "expect": 10},
    {"name": "Example 2", "args": ([-3, -1, -2],), "expect": -1},
    {"name": "Example 3", "args": ([4, -1, 2],), "expect": 5},
]


def late_run(n: int, seed: int) -> list[int]:
    """n small values that drift downwards, then a long upward run in the last tenth: the best
    subarray sits at the very end."""
    rng = random.Random(seed)
    head = [rng.randint(-99, 90) for _ in range(n - n // 10)]
    tail = [rng.randint(-60, 99) for _ in range(n // 10)]
    return head + tail


def all_negative(n: int, seed: int) -> list[int]:
    """n negative values with a single -1 hidden at a random spot: the answer is -1."""
    rng = random.Random(seed)
    nums = [rng.randint(-99, -2) for _ in range(n)]
    nums[rng.randrange(n)] = -1
    return nums


HIDDEN = [
    {"name": "one positive element", "args": ([7],), "expect": 7},
    {"name": "one negative element", "args": ([-5],), "expect": -5},
    {"name": "all zeros", "args": ([0, 0, 0],), "expect": 0},
    {"name": "a zero among negatives", "args": ([-2, 0, -3],), "expect": 0},
    {"name": "all equal negatives", "args": ([-4, -4, -4, -4],), "expect": -4},
    {"name": "all positive: the whole array", "args": ([2, 3, 1],), "expect": 6},
    {"name": "the best run is at the start", "args": ([6, -10, 1, 2],), "expect": 6},
    {"name": "the best run is at the end", "args": ([1, -10, 2, 3, 4],), "expect": 9},
    {"name": "a dip worth crossing", "args": ([5, -2, 5],), "expect": 8},
    {"name": "a dip not worth crossing", "args": ([5, -6, 5],), "expect": 5},
    {"name": "a running sum that touches zero", "args": ([2, -2, 3, -3, 1],), "expect": 3},
    {"name": "extreme values", "args": ([10_000, -10_000, 10_000, -9_999, 10_000],)},
    {"name": "2,000 copies of the largest value", "args": ([10_000] * 2_000,)},
    {
        "name": "15,000 values, the best run at the end",
        "args": (late_run(15_000, 274),),
        "limit_ms": 500,
    },
    {
        "name": "15,000 negative values",
        "args": (all_negative(15_000, 275),),
        "expect": -1,
        "limit_ms": 500,
    },
]


def brute(nums):
    """Every start, with a running sum as the end moves right."""
    best = nums[0]
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            best = max(best, total)
    return best


def naive(nums):
    """The O(n²) loop at its fastest in Python: for each start, the built-in accumulate() gives
    every running sum to the right, and max() picks the largest."""
    return max(max(accumulate(nums[i:])) for i in range(len(nums)))


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 10)
        # Mostly mixed signs; sometimes all negative, where starting at 0 goes wrong.
        low, high = rng.choice([(-9, 9), (-9, 9), (-9, -1), (-3, 9)])
        yield ([rng.randint(low, high) for _ in range(n)],)
