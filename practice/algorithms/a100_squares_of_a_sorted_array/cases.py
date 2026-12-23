"""Tests for Squares of a Sorted Array. Expected outputs come from solution.py, checked against
brute().

No test has a time limit: squaring and then sorting is O(n log n), and Python's sort runs in C, so
on any input small enough to ship it finishes about as fast as the O(n) two-pointer merge. The
large cases check correctness only; the explanation says the interviewer still expects O(n)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([-5, -2, 0, 3, 4],), "expect": [0, 4, 9, 16, 25]},
    {"name": "Example 2", "args": ([-6, -1, 2, 2, 7],), "expect": [1, 4, 4, 36, 49]},
    {"name": "Example 3", "args": ([-3, -3, -1],), "expect": [1, 9, 9]},
]


def mixed(n: int, seed: int, low: int, high: int) -> list[int]:
    """n sorted values drawn from [low, high], with repeats."""
    rng = random.Random(seed)
    return sorted(rng.randint(low, high) for _ in range(n))


HIDDEN = [
    {"name": "one negative number", "args": ([-7],), "expect": [49]},
    {"name": "one zero", "args": ([0],), "expect": [0]},
    {"name": "all positive", "args": ([1, 2, 3, 10],), "expect": [1, 4, 9, 100]},
    {"name": "all negative", "args": ([-10, -4, -2, -1],), "expect": [1, 4, 16, 100]},
    {"name": "zeros and pairs", "args": ([-2, -2, 0, 0, 2, 2],), "expect": [0, 0, 4, 4, 4, 4]},
    {"name": "mirror images", "args": ([-3, -1, 1, 3],), "expect": [1, 1, 9, 9]},
    {"name": "largest square on the left", "args": ([-9, 1, 2],), "expect": [1, 4, 81]},
    {"name": "largest square on the right", "args": ([-1, 0, 9],), "expect": [0, 1, 81]},
    {"name": "all equal", "args": ([5, 5, 5],), "expect": [25, 25, 25]},
    {"name": "extreme values", "args": ([-10_000, 0, 10_000],), "expect": [0, 10**8, 10**8]},
    {"name": "one positive at the end", "args": ([-5, -4, -3, -2, 1],)},
    {"name": "5,000 values around zero", "args": (mixed(5000, 100, -3000, 3000),)},
    {"name": "5,000 negative values", "args": (mixed(5000, 101, -3000, -1),)},
]


def brute(nums):
    return sorted(x * x for x in nums)


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (sorted(rng.randint(-6, 6) for _ in range(rng.randint(1, 10))),)
