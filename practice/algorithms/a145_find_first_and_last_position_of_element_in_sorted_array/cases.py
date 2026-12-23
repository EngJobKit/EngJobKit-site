"""Tests for Find First and Last Position of Element in Sorted Array. Expected outputs come from
solution.py, checked against brute(), a linear scan.

There is no time-limited test: even a scan of 10^5 values takes about a millisecond, so no fair
limit separates O(n) from O(log n) (nor "find any copy, then expand", which is O(n) on long runs).
The large cases check correctness on long runs instead."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 3, 3, 3, 6, 9], 3), "expect": [1, 3]},
    {"name": "Example 2", "args": ([1, 3, 3, 3, 6, 9], 4), "expect": [-1, -1]},
    {"name": "Example 3", "args": ([7, 7, 7, 7], 7), "expect": [0, 3]},
]


def runs(n: int, seed: int) -> list[int]:
    """n sorted values in long runs: each value from 0 upwards repeats 1 to 3,000 times."""
    rng = random.Random(seed)
    nums: list[int] = []
    v = 0
    while len(nums) < n:
        nums += [v] * rng.randint(1, 3000)
        v += rng.randint(1, 3)
    return nums[:n]


BIG = runs(20_000, 145)
MID = BIG[10_000]  # a value whose run is somewhere in the middle
GAP = next(v for v in range(MID, BIG[-1]) if v not in set(BIG))  # absent, inside the range

HIDDEN = [
    {"name": "empty array", "args": ([], 2), "expect": [-1, -1]},
    {"name": "one element, found", "args": ([4], 4), "expect": [0, 0]},
    {"name": "one element, absent", "args": ([4], 5), "expect": [-1, -1]},
    {"name": "one copy", "args": ([1, 2, 3, 4, 5], 4), "expect": [3, 3]},
    {"name": "run at the start", "args": ([2, 2, 2, 5, 8], 2), "expect": [0, 2]},
    {"name": "run at the end", "args": ([2, 5, 8, 8, 8], 8), "expect": [2, 4]},
    {"name": "smaller than everything", "args": ([2, 5, 8, 8, 8], 1), "expect": [-1, -1]},
    {"name": "larger than everything", "args": ([2, 5, 8, 8, 8], 9), "expect": [-1, -1]},
    {"name": "negatives with repeats", "args": ([-7, -7, -3, -3, -3, 0, 0], -3), "expect": [2, 4]},
    {
        "name": "extreme values",
        "args": ([-(10**9), -(10**9), 10**9, 10**9], 10**9),
        "expect": [2, 3],
    },
    {"name": "20,000 copies of the target", "args": ([5] * 20_000, 5), "expect": [0, 19_999]},
    {"name": "20,000 values, a long run inside", "args": (BIG, MID)},
    {"name": "20,000 values, absent", "args": (BIG, GAP), "expect": [-1, -1]},
]


def brute(nums, target):
    found = [i for i, x in enumerate(nums) if x == target]
    return [found[0], found[-1]] if found else [-1, -1]


def random_cases(rng: random.Random):
    for _ in range(300):
        # A small value range makes runs of repeats common.
        nums = sorted(rng.randint(-6, 6) for _ in range(rng.randint(0, 12)))
        yield (nums, rng.randint(-7, 7))
