"""Tests for Majority Element. Every input has a value that fills more than half of it.

The time limit rejects counting each element with nums.count(), which is O(n²). It can't reject
a hash map or sorting (both fast), which use more memory than Boyer-Moore voting; the
explanation says why the interviewer still asks for O(1) space."""

import random
from collections import Counter


def majority_last(n: int, value: int, seed: int) -> list[int]:
    """Other digits first, then the majority value in the back half (n // 2 + 1 copies). Counting
    each element in turn calls count() on n // 2 - 1 losers before it reaches the majority."""
    rng = random.Random(seed)
    others = [rng.choice([d for d in range(10) if d != value]) for _ in range(n - n // 2 - 1)]
    return others + [value] * (n // 2 + 1)


def alternating(n: int, value: int) -> list[int]:
    """The majority value at every even index of an odd-length list: the vote count keeps
    dropping to 0 and only the last element decides it."""
    return [value if i % 2 == 0 else i % 3 + 1 for i in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([5, 1, 5],), "expect": 5},
    {"name": "Example 2", "args": ([3, 8, 8, 3, 8, 3, 8],), "expect": 8},
    {"name": "Example 3", "args": ([-4],), "expect": -4},
]

HIDDEN = [
    {"name": "two equal", "args": ([2, 2],), "expect": 2},
    {"name": "majority comes last", "args": ([1, 4, 4],), "expect": 4},
    {"name": "all equal", "args": ([6, 6, 6, 6],), "expect": 6},
    {"name": "even length, one more than half", "args": ([1, 2, 1, 2, 1, 1],), "expect": 1},
    {"name": "majority grouped at the end", "args": ([1, 2, 3, 9, 9, 9, 9],), "expect": 9},
    {"name": "majority grouped at the start", "args": ([9, 9, 9, 9, 1, 2, 3],), "expect": 9},
    {"name": "the leader changes", "args": ([1, 1, 2, 2, 2, 3, 3, 2, 2],), "expect": 2},
    {"name": "negative values", "args": ([-5, -5, 2, -5],), "expect": -5},
    {"name": "zero", "args": ([0, 7, 0],), "expect": 0},
    {"name": "largest values", "args": ([10**9, -(10**9), 10**9],), "expect": 10**9},
    {"name": "40,001 values, alternating", "args": (alternating(40_001, 5),), "expect": 5},
    {
        "name": "40,000 values, majority in the back half",
        "args": (majority_last(40_000, 7, seed=60),),
        "expect": 7,
        "limit_ms": 500,
    },
]


def brute(nums):
    return Counter(nums).most_common(1)[0][0]


def naive(nums):
    """The O(n²) shortcut the large test must reject: count() every element until one fills
    more than half. count() runs in C, so this is much faster than a Python double loop."""
    for x in nums:
        if nums.count(x) > len(nums) // 2:
            return x


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 11)
        value = rng.randint(-3, 3)
        winners = n // 2 + 1 + rng.randint(0, n - n // 2 - 1)
        nums = [value] * winners + [rng.randint(-3, 3) for _ in range(n - winners)]
        rng.shuffle(nums)
        yield (nums,)
