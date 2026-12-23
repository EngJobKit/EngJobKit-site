"""Tests for Find the Duplicate Number. The tests can only check the returned value: they can't
tell whether a solution changed nums or used O(n) extra memory, which the problem forbids (the
explanation says so). The large tests reject the O(n²) pair check."""

import random
from collections import Counter

SHOWN = [
    {"name": "Example 1", "args": ([4, 6, 5, 1, 3, 2, 3],), "expect": 3},
    {"name": "Example 2", "args": ([2, 2, 2, 2],), "expect": 2},
    {"name": "Example 3", "args": ([1, 1],), "expect": 1},
]


def one_extra_copy(n: int, dup: int, seed: int) -> list[int]:
    """1..n shuffled, plus a second copy of dup, with both copies of dup moved to the end: a
    scan that checks each value against the rest finds it last."""
    rng = random.Random(seed)
    values = [v for v in range(1, n + 1) if v != dup]
    rng.shuffle(values)
    return values + [dup, dup]


def many_copies(n: int, distinct: int, dup: int, seed: int) -> list[int]:
    """n + 1 values: `distinct` different values (small ones, to keep the input short) shuffled
    at the front, then dup repeated to fill the rest."""
    rng = random.Random(seed)
    values = [v for v in range(1, distinct + 1) if v != dup]
    rng.shuffle(values)
    return values + [dup] * (n + 1 - len(values))


HIDDEN = [
    {"name": "duplicate at the front", "args": ([3, 3, 1, 2],), "expect": 3},
    {"name": "duplicate at the end", "args": ([1, 2, 3, 4, 4],), "expect": 4},
    {"name": "duplicate is 1", "args": ([2, 1, 3, 1],), "expect": 1},
    {"name": "duplicate is n", "args": ([5, 1, 2, 5, 3, 4],), "expect": 5},
    {"name": "three copies, sum formula fails", "args": ([1, 3, 3, 3],), "expect": 3},
    {"name": "copies spread out", "args": ([6, 2, 7, 6, 1, 6, 4, 6],), "expect": 6},
    {"name": "self loop at index 1", "args": ([1, 1, 2],), "expect": 1},
    {"name": "a cycle not reachable from index 0", "args": ([1, 2, 2, 4, 3],), "expect": 2},
    {"name": "long path into the cycle", "args": ([1, 2, 3, 4, 5, 6, 7, 8, 9, 9],), "expect": 9},
    {"name": "1,000 values", "args": (one_extra_copy(999, 500, 1510),)},
    {"name": "16,001 values", "args": (one_extra_copy(16_000, 8_123, 151),), "limit_ms": 500},
    {
        "name": "30,001 values, many copies",
        "args": (many_copies(30_000, 8_000, 7, 152),),
        "limit_ms": 500,
    },
]


def brute(nums):
    return next(v for v, c in Counter(nums).items() if c > 1)


def naive(nums):
    """The O(n²) approach the large tests must reject: check each value against the rest."""
    for i, x in enumerate(nums):
        if x in nums[i + 1 :]:
            return x


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(1, 9)
        dup = rng.randint(1, n)
        copies = rng.randint(2, n + 1)
        others = rng.sample([v for v in range(1, n + 1) if v != dup], n + 1 - copies)
        nums = others + [dup] * copies
        rng.shuffle(nums)
        yield (nums,)
