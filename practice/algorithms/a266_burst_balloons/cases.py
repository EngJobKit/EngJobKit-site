"""Tests for Burst Balloons. Expected outputs come from solution.py, checked against brute(),
which simulates every order of bursts (with a memo on the balloons left), on every small case
and on random ones.

The time-limited tests defeat any exponential search: the interval recursion without a memo
(naive() below), trying every order, or a memo keyed on the set of balloons left (2^n keys).
The O(n^3) table finishes 200 balloons in well under a tenth of the limit, and a memoized
top-down solution fits too."""

import random
from functools import cache

SHOWN = [
    {"name": "Example 1", "args": ([4, 1, 6, 2],), "expect": 84},
    {"name": "Example 2", "args": ([9, 9],), "expect": 90},
    {"name": "Example 3", "args": ([3, 0, 7],), "expect": 28},
]


def random_row(seed: int, n: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, 100) for _ in range(n)]


HIDDEN = [
    {"name": "one balloon", "args": ([7],), "expect": 7},
    {"name": "one balloon worth 0", "args": ([0],), "expect": 0},
    {"name": "all zeros", "args": ([0, 0, 0, 0],), "expect": 0},
    {"name": "two balloons: the smaller goes first", "args": ([3, 5],), "expect": 20},
    {"name": "smallest first is not best", "args": ([2, 5, 1, 4],), "expect": 72},
    {"name": "all equal", "args": ([2, 2, 2, 2, 2],)},
    {"name": "increasing", "args": ([1, 2, 3, 4, 5, 6, 7],)},
    {"name": "decreasing", "args": ([7, 6, 5, 4, 3, 2, 1],)},
    {"name": "zeros between big balloons", "args": ([5, 0, 5, 0, 5],)},
    {"name": "ones everywhere", "args": ([1, 1, 1, 1, 1, 1],), "expect": 6},
    {"name": "largest values", "args": ([100] * 9,)},
    {"name": "ten mixed balloons", "args": ([8, 3, 0, 9, 1, 7, 2, 6, 4, 5],)},
    # Any exponential search never finishes these; the O(n^3) table needs a few ms.
    {"name": "120 balloons", "args": (random_row(12, 120),), "limit_ms": 1000},
    {"name": "200 balloons", "args": (random_row(20, 200),), "limit_ms": 2000},
]


def brute(nums):
    """Burst every remaining balloon next, in turn, and keep the best total (small n only)."""

    @cache
    def most(left: tuple[int, ...]) -> int:
        if not left:
            return 0
        best = 0
        for i, v in enumerate(left):
            before = left[i - 1] if i > 0 else 1
            after = left[i + 1] if i + 1 < len(left) else 1
            best = max(best, before * v * after + most(left[:i] + left[i + 1 :]))
        return best

    return most(tuple(nums))


def naive(nums):
    """The right recursion, but without the memo: exponential."""
    vals = [1, *nums, 1]

    def best(left, right):
        most = 0
        for k in range(left + 1, right):
            coins = best(left, k) + best(k, right) + vals[left] * vals[k] * vals[right]
            most = max(most, coins)
        return most

    return best(0, len(vals) - 1)


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 8)
        top = rng.choice([3, 10, 100])
        yield ([rng.randint(0, top) for _ in range(n)],)
