"""Tests for Maximum Subsequence Score. Expected outputs come from solution.py, checked against
brute() (every set of k indices, so the hidden tests without a time limit stay small). Several
answers exceed 2^31, so the Java and C++ signatures return a 64-bit long."""

import random
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": ([2, 1, 4, 3], [3, 5, 1, 4], 2), "expect": 16},
    {"name": "Example 2", "args": ([5, 5, 5], [2, 7, 3], 1), "expect": 35},
    {"name": "Example 3", "args": ([0, 6, 2, 9], [8, 1, 6, 2], 3), "expect": 22},
]

BIG = 100_000


def random_arrays(n: int, k: int, seed: int, top: int = BIG) -> tuple[list[int], list[int], int]:
    rng = random.Random(seed)
    return [rng.randint(0, top) for _ in range(n)], [rng.randint(0, top) for _ in range(n)], k


def opposed(n: int, k: int, seed: int) -> tuple[list[int], list[int], int]:
    """nums1 large where nums2 is small and the other way round, shuffled: the best set is a
    compromise, and every candidate minimum has a different best set."""
    rng = random.Random(seed)
    nums2 = [rng.randint(1, BIG) for _ in range(n)]
    nums1 = [max(0, BIG - x + rng.randint(-5_000, 5_000)) for x in nums2]
    return nums1, nums2, k


HIDDEN = [
    {"name": "one index", "args": ([7], [3], 1), "expect": 21},
    {"name": "k = n", "args": ([1, 2, 3], [4, 5, 6], 3), "expect": 24},
    {"name": "trade a little minimum for sum", "args": ([1, 1, 10], [10, 10, 9], 2), "expect": 99},
    {"name": "a zero in nums2", "args": ([4, 7], [0, 9], 2), "expect": 0},
    {"name": "zeros in nums1", "args": ([0, 0, 5, 0], [9, 8, 1, 7], 2), "expect": 5},
    {"name": "all equal", "args": ([3, 3, 3, 3], [2, 2, 2, 2], 2), "expect": 12},
    {"name": "ties in nums2", "args": ([5, 1, 4, 2], [3, 3, 3, 8], 3)},
    {"name": "the new value is popped at once", "args": ([5, 6, 1], [3, 2, 1], 2), "expect": 22},
    {
        "name": "answer over 2^31",
        "args": ([BIG, BIG, BIG, 1], [BIG, BIG, BIG, BIG], 3),
        "expect": 30_000_000_000,
    },
    {"name": "every value at the maximum", "args": ([BIG] * 5, [BIG] * 5, 5)},
    {"name": "12 random indices, k = 6", "args": random_arrays(12, 6, 3)},
    {"name": "12 opposed values, k = 4", "args": opposed(12, 4, 4)},
    {
        "name": "6,000 random indices, k = 3,000",
        "args": random_arrays(6_000, 3_000, 5),
        "limit_ms": 500,
    },
    {"name": "6,000 opposed values, k = 100", "args": opposed(6_000, 100, 6), "limit_ms": 500},
]


def brute(nums1, nums2, k):
    best = 0
    for chosen in combinations(range(len(nums1)), k):
        best = max(best, sum(nums1[i] for i in chosen) * min(nums2[i] for i in chosen))
    return best


def naive(nums1, nums2, k):
    """Fix the index with the smallest nums2, then sort the allowed nums1 values to take the
    k - 1 largest: O(n² log n). The large tests must reject it."""
    best = 0
    n = len(nums1)
    for i in range(n):
        others = sorted(
            (nums1[j] for j in range(n) if j != i and nums2[j] >= nums2[i]), reverse=True
        )
        if len(others) >= k - 1:
            best = max(best, (nums1[i] + sum(others[: k - 1])) * nums2[i])
    return best


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 8)
        top = rng.choice([3, 10, BIG])
        nums1 = [rng.randint(0, top) for _ in range(n)]
        nums2 = [rng.randint(0, top) for _ in range(n)]
        yield (nums1, nums2, rng.randint(1, n))
