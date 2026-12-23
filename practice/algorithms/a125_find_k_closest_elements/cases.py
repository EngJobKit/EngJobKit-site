"""Tests for Find K Closest Elements. With n at most 10,000, a sort or a linear scan finishes in a
few milliseconds, so no time limit can separate them from the O(log n + k) binary search: the
large inputs check correctness only (the explanation says so)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 3, 5, 8, 9, 12], 3, 7), "expect": [5, 8, 9]},
    {"name": "Example 2", "args": ([2, 4, 6, 8], 2, 20), "expect": [6, 8]},
    {"name": "Example 3", "args": ([10, 20, 30, 40], 1, 25), "expect": [20]},
]


def sorted_values(n: int, k: int, seed: int) -> tuple[list[int], int, int]:
    """n sorted random values with duplicates, and an x picked at random from their range."""
    rng = random.Random(seed)
    arr = sorted(rng.randint(-10_000, 10_000) for _ in range(n))
    return arr, k, rng.randint(-10_000, 10_000)


HIDDEN = [
    {"name": "one element", "args": ([7], 1, 7), "expect": [7]},
    {"name": "k = len(arr)", "args": ([1, 2, 3], 3, 100), "expect": [1, 2, 3]},
    {"name": "x below everything", "args": ([5, 6, 7, 8], 2, -3), "expect": [5, 6]},
    {"name": "x above everything, negatives", "args": ([-5, -4, -3], 1, 10), "expect": [-3]},
    {"name": "x in the array", "args": ([1, 2, 3, 4, 5, 6], 3, 4), "expect": [3, 4, 5]},
    {"name": "tie goes to the smaller value", "args": ([1, 2, 3, 4], 2, 2), "expect": [1, 2]},
    {"name": "x halfway between two", "args": ([1, 3, 5, 7], 2, 4), "expect": [3, 5]},
    {
        "name": "duplicates fool absolute values",
        "args": ([1, 1, 2, 2, 2, 2, 2, 3, 3], 3, 3),
        "expect": [2, 3, 3],
    },
    {"name": "all equal", "args": ([4, 4, 4, 4, 4], 3, 9), "expect": [4, 4, 4]},
    {
        "name": "negatives with a tie",
        "args": ([-10, -6, -2, 0, 3, 7], 3, -5),
        "expect": [-10, -6, -2],
    },
    {"name": "answer at the start", "args": ([0, 1, 2, 50, 60, 70], 3, 1), "expect": [0, 1, 2]},
    {"name": "answer at the end", "args": ([0, 10, 20, 98, 99, 100], 2, 99), "expect": [98, 99]},
    {"name": "extreme values", "args": ([-10_000, 0, 10_000], 2, 10_000), "expect": [0, 10_000]},
    {"name": "10,000 values, k = 500", "args": sorted_values(10_000, 500, seed=125)},
    {"name": "10,000 values, k = 9,999", "args": sorted_values(10_000, 9_999, seed=1250)},
]


def brute(arr, k, x):
    """Sort by (distance, value), take k, and sort them back into order."""
    return sorted(sorted(arr, key=lambda a: (abs(a - x), a))[:k])


def random_cases(rng: random.Random):
    for _ in range(300):
        arr = sorted(rng.randint(-9, 9) for _ in range(rng.randint(1, 10)))
        yield (arr, rng.randint(1, len(arr)), rng.randint(-12, 12))
