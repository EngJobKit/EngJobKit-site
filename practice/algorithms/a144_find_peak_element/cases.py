"""Tests for Find Peak Element. Any peak is accepted: checker.py checks that the answer is an index
whose value beats its neighbors. brute() returns the index of the largest value, which is always
a peak, and the build checks the reference's answer with the same checker.

There is no time-limited test: a scan of the largest allowed input (1,000 values) takes
microseconds, so no fair limit separates O(n) from O(log n). The large cases check correctness on
long arrays with the peaks in different places instead."""

import random

TOP = 2**31 - 1

SHOWN = [
    {"name": "Example 1", "args": ([2, 4, 7, 3],), "expect": 2},
    {"name": "Example 2", "args": ([5, 1, 6, 2, 8, 0],), "expect": 2},
    {"name": "Example 3", "args": ([3, 5, 8, 12],), "expect": 3},
]


def no_equal_neighbors(n: int, seed: int, low: int, high: int) -> list[int]:
    """n random values in [low, high] with no two neighbors equal."""
    rng = random.Random(seed)
    nums = [rng.randint(low, high)]
    while len(nums) < n:
        v = rng.randint(low, high)
        if v != nums[-1]:
            nums.append(v)
    return nums


def mountain(n: int, peak: int) -> list[int]:
    """Strictly rising up to index peak, then strictly falling: exactly one peak."""
    return [i if i <= peak else 2 * peak - i for i in range(n)]


HIDDEN = [
    {"name": "one element", "args": ([7],), "expect": 0},
    {"name": "two elements, rising", "args": ([1, 2],), "expect": 1},
    {"name": "two elements, falling", "args": ([2, 1],), "expect": 0},
    {"name": "only rising", "args": ([-3, 0, 4, 9, 15, 22],), "expect": 5},
    {"name": "only falling", "args": ([40, 30, 20, 10],), "expect": 0},
    {"name": "a valley: peaks at both ends", "args": ([5, 3, 1, 2, 4],)},
    {"name": "zigzag", "args": ([1, 3, 2, 4, 3, 5, 4],)},
    {"name": "extreme values", "args": ([-TOP, TOP, -TOP],), "expect": 1},
    {"name": "rising to the largest value", "args": ([TOP - 2, TOP - 1, TOP],), "expect": 2},
    {"name": "falling from the smallest values", "args": ([-TOP + 1, -TOP],), "expect": 0},
    {"name": "1,000 values, only rising", "args": (list(range(1000)),), "expect": 999},
    {"name": "1,000 values, one peak near the start", "args": (mountain(1000, 1),), "expect": 1},
    {"name": "1,000 values, one peak inside", "args": (mountain(1000, 618),), "expect": 618},
    {"name": "1,000 random values", "args": (no_equal_neighbors(1000, 144, -TOP, TOP),)},
]


def brute(nums):
    return nums.index(max(nums))


def random_cases(rng: random.Random):
    for _ in range(300):
        # A small value range makes many peaks and valleys.
        yield (no_equal_neighbors(rng.randint(1, 10), rng.randrange(10**9), -5, 5),)
