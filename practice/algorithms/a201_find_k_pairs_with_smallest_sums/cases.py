"""Tests for Find K Pairs with Smallest Sums. Sums can tie at the cut, so checker.py accepts any k
pairs made from distinct positions whose sums are the k smallest. Expected outputs come from
solution.py, checked against brute() through the same checker."""

import heapq
import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([1, 4, 9], [2, 3, 8], 4),
        "expect": [[1, 2], [1, 3], [4, 2], [4, 3]],
    },
    {"name": "Example 2", "args": ([0, 0, 5], [1, 6], 3), "expect": [[0, 1], [0, 1], [0, 6]]},
    {"name": "Example 3", "args": ([-3], [-2, 5], 2), "expect": [[-3, -2], [-3, 5]]},
]


def sorted_values(n: int, low: int, high: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return sorted(rng.randint(low, high) for _ in range(n))


HIDDEN = [
    {"name": "every pair is equal", "args": ([1, 1], [1, 1], 4), "expect": [[1, 1]] * 4},
    {"name": "ties at the cut", "args": ([0, 0, 0], [0, 0], 4)},
    {"name": "k is every pair", "args": ([1, 2], [3], 2), "expect": [[1, 3], [2, 3]]},
    {"name": "negative values", "args": ([-5, -1, 0], [-3, 2], 4)},
    {
        "name": "extreme values",
        "args": ([-(10**9), 10**9], [-(10**9), 10**9], 3),
        "expect": [[-(10**9), -(10**9)], [-(10**9), 10**9], [10**9, -(10**9)]],
    },
    {"name": "nums1 has one value", "args": ([7], [1, 2, 3, 4, 5], 3)},
    {"name": "nums2 has one value", "args": (list(range(1, 21)), [100], 5)},
    {"name": "all from the first row", "args": ([1, 100], [1, 2, 3, 4], 4)},
    {"name": "all from the first column", "args": ([1, 2, 3, 4], [1, 100], 4)},
    {"name": "k = 1", "args": ([3, 5, 7], [-2, 0, 9], 1), "expect": [[3, -2]]},
    {
        "name": "50 by 50 with duplicates",
        "args": (sorted_values(50, -20, 20, 3), sorted_values(50, -20, 20, 4), 100),
    },
    {
        "name": "6,000 by 6,000, k = 6,000",
        "args": (sorted_values(6_000, -999, 999, 5), sorted_values(6_000, -999, 999, 6), 6_000),
        "limit_ms": 500,
    },
    {
        "name": "6,000 by 6,000, many ties",
        "args": (sorted_values(6_000, 0, 60, 7), sorted_values(6_000, 0, 60, 8), 6_000),
        "limit_ms": 500,
    },
]


def brute(nums1, nums2, k):
    pairs = [[u, v] for u in nums1 for v in nums2]
    return sorted(pairs, key=sum)[:k]


def naive(nums1, nums2, k):
    """Look at every pair (only the first k of each array can matter), keeping the k smallest in
    a heap: O(n1·n2·log k), up to 10^8 pairs. The large tests must reject it."""
    candidates = ((u + v, u, v) for u in nums1[:k] for v in nums2[:k])
    return [[u, v] for _, u, v in heapq.nsmallest(k, candidates)]


def random_cases(rng: random.Random):
    for _ in range(300):
        nums1 = sorted(rng.randint(-5, 5) for _ in range(rng.randint(1, 6)))
        nums2 = sorted(rng.randint(-5, 5) for _ in range(rng.randint(1, 6)))
        yield (nums1, nums2, rng.randint(1, len(nums1) * len(nums2)))
