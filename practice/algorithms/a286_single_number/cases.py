"""Tests for Single Number. Expected outputs come from solution.py, checked against brute(), which
counts every value.

The two 15,001-number tests have a time limit that rejects counting each value with a scan
(naive()). Nothing can test the follow-up's O(1) extra space: a set or a dict passes too."""

import random
from collections import Counter

SHOWN = [
    {"name": "Example 1", "args": ([7, 3, 5, 3, 7],), "expect": 5},
    {"name": "Example 2", "args": ([-4, 9, 9],), "expect": -4},
    {"name": "Example 3", "args": ([12],), "expect": 12},
]


def shuffled_pairs(n: int, seed: int) -> list[int]:
    """n // 2 distinct pairs in random order (small values keep the JSON short), then the single
    number last, where checking values from the front finds it last."""
    rng = random.Random(seed)
    values = rng.sample(range(-4999, 5000), n // 2 + 1)
    single = values.pop()
    nums = values + values
    rng.shuffle(nums)
    return nums + [single]


def sorted_pairs(n: int, seed: int) -> list[int]:
    """Each pair side by side, in increasing order, and the single number at the end."""
    rng = random.Random(seed)
    values = rng.sample(range(-4999, 5000), n // 2 + 1)
    single = values.pop()
    values.sort()
    return [v for v in values for _ in range(2)] + [single]


HIDDEN = [
    {"name": "one negative element", "args": ([-30000],), "expect": -30000},
    {"name": "the single one first", "args": ([5, 1, 1],), "expect": 5},
    {"name": "the single one last", "args": ([2, 8, 2, 8, 3],), "expect": 3},
    {"name": "the single one is zero", "args": ([4, 0, 4],), "expect": 0},
    {"name": "pairs side by side", "args": ([1, 1, 2, 2, 3, 3, 4],), "expect": 4},
    {"name": "a value and its negative", "args": ([-6, 6, -6, 2, 2],), "expect": 6},
    {"name": "the extremes", "args": ([30000, -30000, 30000],), "expect": -30000},
    {"name": "the single one shares bits with the rest", "args": ([1, 2, 4, 1, 2, 4, 7],)},
    {"name": "1,001 numbers", "args": (shuffled_pairs(1001, 2861),)},
    {
        "name": "15,001 numbers, the single one last",
        "args": (shuffled_pairs(15_001, 286),),
        "limit_ms": 250,
    },
    {
        "name": "15,001 numbers, pairs side by side",
        "args": (sorted_pairs(15_001, 2862),),
        "limit_ms": 250,
    },
]


def brute(nums):
    counts = Counter(nums)
    return next(x for x, c in counts.items() if c == 1)


def naive(nums):
    """The O(n^2) approach the time limits reject: count each value with a scan of the list.
    list.count runs in C, so this is far faster than a Python double loop."""
    for x in nums:
        if nums.count(x) == 1:
            return x
    return None


def random_cases(rng: random.Random):
    for _ in range(200):
        values = rng.sample(range(-20, 21), rng.randint(1, 8))
        single = values.pop()
        nums = values + values + [single]
        rng.shuffle(nums)
        yield (nums,)
