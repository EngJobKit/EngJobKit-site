"""Tests for Contains Duplicate II. Expected outputs come from solution.py, checked against
brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([4, 7, 2, 7], 2), "expect": True},
    {"name": "Example 2", "args": ([5, 1, 8, 5], 2), "expect": False},
    {"name": "Example 3", "args": ([2, 8, 3, 2, 1, 2], 2), "expect": True},
]


def repeats_just_too_far(m: int) -> tuple[list[int], int]:
    """0..m-1 twice, with k = m - 1: every value repeats exactly k + 1 indices later, so nothing
    is close enough, and checking the next k elements scans k values at every index."""
    return list(range(m)) * 2, m - 1


def distinct_then_a_pair(n: int, seed: int) -> tuple[list[int], int]:
    """n - 1 distinct values in random order, then a copy of the last one, with k = n: the only
    pair is the last two elements, so searching ahead from each index scans the rest of the
    array every time."""
    nums = list(range(n - 1))
    random.Random(seed).shuffle(nums)
    return nums + [nums[-1]], n


HIDDEN = [
    {"name": "one element", "args": ([1], 1), "expect": False},
    {"name": "k = 0", "args": ([1, 1], 0), "expect": False},
    {"name": "neighbours, k = 1", "args": ([1, 1], 1), "expect": True},
    {"name": "all equal, k = 0", "args": ([3, 3, 3], 0), "expect": False},
    {"name": "k + 1 apart", "args": ([1, 2, 3, 1], 2), "expect": False},
    {"name": "exactly k apart", "args": ([1, 2, 3, 1], 3), "expect": True},
    {"name": "k larger than the array", "args": ([1, 2, 3, 1], 100), "expect": True},
    {"name": "k larger, all distinct", "args": ([1, 2, 3], 10), "expect": False},
    {"name": "negative values", "args": ([-1, 5, -1], 2), "expect": True},
    {
        "name": "only the later pair is close",
        "args": ([5, 1, 2, 3, 5, 4, 5], 2),
        "expect": True,
    },
    {
        "name": "extreme values",
        "args": ([10**9, -(10**9), 0, 10**9, -(10**9)], 2),
        "expect": False,
    },
    {
        "name": "19,000 numbers, every repeat k + 1 apart",
        "args": repeats_just_too_far(9_500),
        "limit_ms": 500,
    },
    {
        "name": "17,000 numbers, k = n, the only pair at the end",
        "args": distinct_then_a_pair(17_000, 77),
        "limit_ms": 500,
    },
]


def brute(nums, k):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j] and j - i <= k:
                return True
    return False


def naive(nums, k):
    """The O(n · k) approach the large tests must reject: search the next k elements for each
    value. The search runs in C, so it is far faster than brute()."""
    return any(x in nums[i + 1 : i + k + 1] for i, x in enumerate(nums))


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 10)
        nums = [rng.randint(-4, 4) for _ in range(n)]
        yield (nums, rng.randint(0, n + 1))
