"""Tests for Subsets II. The answer is a list of subsets where neither order matters ("compare":
"unordered_nested" in problem.json).

The time-limited tests have 24 numbers with many repeats. They defeat brute(), which builds all
2**24 (about 16.8 million) selections and drops the repeats with a set, while the answer has at
most a few hundred subsets."""

import random
from itertools import combinations


def shuffled(values: list[int], seed: int) -> list[int]:
    values = values[:]
    random.Random(seed).shuffle(values)
    return values


SHOWN = [
    {
        "name": "Example 1",
        "args": ([5, 1, 5],),
        "expect": [[], [1], [1, 5], [1, 5, 5], [5], [5, 5]],
    },
    {
        "name": "Example 2",
        "args": ([-3, -3, -3],),
        "expect": [[], [-3], [-3, -3], [-3, -3, -3]],
    },
    {"name": "Example 3", "args": ([6, 0],), "expect": [[], [6], [0], [6, 0]]},
]

HIDDEN = [
    {"name": "one number", "args": ([0],), "expect": [[], [0]]},
    {"name": "two equal numbers", "args": ([10, 10],), "expect": [[], [10], [10, 10]]},
    {"name": "no repeats", "args": ([3, -1, 4, 2],)},
    {"name": "two pairs", "args": ([2, 1, 2, 1],)},
    {"name": "copies at both ends", "args": ([7, 1, 2, 7],)},
    {"name": "the extremes, repeated", "args": ([-10, 10, -10, 10, 0],)},
    {"name": "decreasing, with repeats", "args": ([9, 9, 8, 7, 7, 7, 5],)},
    {"name": "ten copies of one value", "args": ([4] * 10,)},
    {"name": "ten numbers, no repeats", "args": (shuffled(list(range(-5, 5)), 206),)},
    {"name": "ten numbers, three values", "args": ([1, 2, 3, 1, 2, 3, 1, 2, 3, 1],)},
    {"name": "24 copies of one value", "args": ([8] * 24,), "limit_ms": 500},
    {
        "name": "twelve 7s and twelve -7s, shuffled",
        "args": (shuffled([7] * 12 + [-7] * 12, 2061),),
        "limit_ms": 500,
    },
    {
        "name": "eight each of 1, 2 and 3, shuffled",
        "args": (shuffled([1, 2, 3] * 8, 2062),),
        "limit_ms": 500,
    },
]


def brute(nums):
    """Every selection of elements, from the standard library, sorted so that equal subsets are
    equal tuples, with the repeats dropped by a set. It builds all 2**n selections, which is
    also why the time-limited tests reject it."""
    nums = sorted(nums)
    found = {c for size in range(len(nums) + 1) for c in combinations(nums, size)}
    return [list(c) for c in found]


def random_cases(rng: random.Random):
    for _ in range(300):  # a few values only, so repeats are common
        yield ([rng.randint(-3, 3) for _ in range(rng.randint(1, 9))],)
