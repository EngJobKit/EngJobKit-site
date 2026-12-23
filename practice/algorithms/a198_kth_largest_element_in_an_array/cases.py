"""Tests for Kth Largest Element in an Array. Expected outputs come from solution.py, checked
against brute() (sort and index).

No time limit can reject sorting in Python (sorted() runs in C), so the large tests reject the
O(n·k) "remove the maximum k - 1 times" approach, and their shapes (sorted input, one repeated
value) make a fixed-pivot or two-way-partition quickselect quadratic."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([7, 2, 9, 4, 1], 2), "expect": 7},
    {"name": "Example 2", "args": ([4, 6, 6, 1, 6, 3, 2], 4), "expect": 4},
    {"name": "Example 3", "args": ([-3], 1), "expect": -3},
]


def random_values(n: int, bound: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(-bound, bound) for _ in range(n)]


HIDDEN = [
    {"name": "duplicates count separately", "args": ([5, 5, 3], 2), "expect": 5},
    {"name": "all equal", "args": ([8, 8, 8, 8], 3), "expect": 8},
    {"name": "k = n is the minimum", "args": ([3, 1, 2], 3), "expect": 1},
    {"name": "k = 1 is the maximum", "args": ([3, 10, 2, 7], 1), "expect": 10},
    {"name": "negative values", "args": ([-1, -7, -3, -5], 2), "expect": -3},
    {"name": "sorted ascending", "args": (list(range(1, 21)), 6), "expect": 15},
    {"name": "sorted descending", "args": (list(range(20, 0, -1)), 15), "expect": 6},
    {"name": "extreme values", "args": ([10_000, -10_000, 0, 10_000, -10_000], 3), "expect": 0},
    {"name": "two values, many times", "args": ([1, 2] * 15, 16), "expect": 1},
    {"name": "500 values", "args": (random_values(500, 10_000, 9), 123)},
    {
        "name": "20,000 random values, the median",
        "args": (random_values(20_000, 999, 1), 10_000),
        "limit_ms": 500,
    },
    {
        "name": "20,000 sorted values",
        "args": (sorted(random_values(20_000, 999, 2)), 12_000),
        "limit_ms": 500,
    },
    {"name": "40,000 copies of one value", "args": ([7] * 40_000, 20_000), "limit_ms": 500},
]


def brute(nums, k):
    return sorted(nums)[len(nums) - k]


def naive(nums, k):
    """Remove the maximum k - 1 times: each round scans the list, so O(n·k). The large tests
    must reject it."""
    rest = list(nums)
    for _ in range(k - 1):
        rest.remove(max(rest))
    return max(rest)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 12)
        bound = rng.choice([2, 9, 10_000])
        nums = [rng.randint(-bound, bound) for _ in range(n)]
        yield (nums, rng.randint(1, n))
