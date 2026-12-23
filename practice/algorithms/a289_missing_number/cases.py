"""Tests for Missing Number. Expected outputs come from solution.py, checked against brute(), which
compares the list with the whole range.

The two 15,000-number tests have a time limit that rejects checking each candidate with a scan of
the list (naive()). Sorting and sets pass, and nothing can test the follow-up's O(1) extra space."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([4, 0, 3, 1],), "expect": 2},
    {"name": "Example 2", "args": ([1, 2],), "expect": 0},
    {"name": "Example 3", "args": ([0],), "expect": 1},
]


def descending_without_n(n: int) -> list[int]:
    """n - 1 down to 0: the missing number is n itself, so a scan for each candidate checks them
    all, and each scan finds its number only after passing the larger ones."""
    return list(range(n - 1, -1, -1))


def shuffled_without(n: int, missing: int, seed: int) -> list[int]:
    nums = [x for x in range(n + 1) if x != missing]
    random.Random(seed).shuffle(nums)
    return nums


HIDDEN = [
    {"name": "one number, 0 missing", "args": ([1],), "expect": 0},
    {"name": "n is missing", "args": ([1, 0],), "expect": 2},
    {"name": "the middle one missing", "args": ([2, 0],), "expect": 1},
    {"name": "sorted, a gap in the middle", "args": ([0, 1, 2, 4, 5, 6],), "expect": 3},
    {"name": "descending, 0 missing", "args": ([5, 4, 3, 2, 1],), "expect": 0},
    {"name": "shuffled, n missing", "args": ([3, 1, 0, 2],), "expect": 4},
    {"name": "1,000 numbers", "args": (shuffled_without(1000, 617, 289),), "expect": 617},
    {
        "name": "15,000 numbers in descending order, n missing",
        "args": (descending_without_n(15_000),),
        "expect": 15_000,
        "limit_ms": 100,
    },
    {
        "name": "15,000 shuffled numbers",
        "args": (shuffled_without(15_000, 14_997, 2890),),
        "expect": 14_997,
        "limit_ms": 100,
    },
]


def brute(nums):
    return (set(range(len(nums) + 1)) - set(nums)).pop()


def naive(nums):
    """The O(n^2) approach the time limits reject: try each candidate with a scan of the list.
    The `in` scan runs in C, so this is far faster than a Python double loop."""
    for i in range(len(nums) + 1):
        if i not in nums:
            return i
    return None


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 12)
        yield (shuffled_without(n, rng.randint(0, n), rng.randrange(10**6)),)
