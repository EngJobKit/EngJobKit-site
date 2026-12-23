"""Tests for Maximum Sum Circular Subarray. Expected outputs come from solution.py, checked
against brute()."""

import itertools
import random

SHOWN = [
    {"name": "Example 1", "args": ([4, -1, -6, 2, 3],), "expect": 9},
    {"name": "Example 2", "args": ([6, -2, 3, -10],), "expect": 7},
    {"name": "Example 3", "args": ([-4, -1, -7],), "expect": -1},
]


def wrapping(n: int, seed: int) -> list[int]:
    """Small values, mostly positive near both ends and mostly negative in the middle, so the
    best run wraps around the end of the array."""
    rng = random.Random(seed)
    out = []
    for i in range(n):
        near_end = i < n // 6 or i >= n - n // 6
        out.append(rng.randint(-6, 9) if near_end else rng.randint(-9, 6))
    return out


def all_negative(n: int, seed: int) -> list[int]:
    """Every value negative, with the single largest one (-1) at the very end."""
    rng = random.Random(seed)
    return [rng.randint(-9, -2) for _ in range(n - 1)] + [-1]


def randoms(n: int, low: int, high: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]


HIDDEN = [
    {"name": "one positive", "args": ([5],), "expect": 5},
    {"name": "one negative", "args": ([-5],), "expect": -5},
    {"name": "two elements", "args": ([-1, 3],), "expect": 3},
    {"name": "all positive: the whole circle", "args": ([1, 2, 3],), "expect": 6},
    {"name": "all zeros", "args": ([0, 0, 0],), "expect": 0},
    {"name": "negatives and a zero", "args": ([-3, 0, -2],), "expect": 0},
    {"name": "both ends, wrapped", "args": ([8, -20, 1, -20, 8],), "expect": 16},
    {"name": "wrap past a negative", "args": ([2, -1, 2, -1, 2],), "expect": 5},
    {"name": "largest values", "args": ([30000, -30000, 30000],), "expect": 60000},
    {"name": "1,000 copies of the largest value", "args": ([30000] * 1000,), "expect": 30_000_000},
    {
        "name": "1,000 values across the whole range",
        "args": (randoms(1000, -30000, 30000, seed=255),),
    },
    # Trying every start and length is O(n^2): seconds for 20,000 values, even with the inner
    # loop done in C over prefix sums.
    {
        "name": "20,000 values, best run wraps",
        "args": (wrapping(20_000, seed=255),),
        "limit_ms": 500,
    },
    {"name": "20,000 negative values", "args": (all_negative(20_000, seed=2550),), "limit_ms": 500},
]


def brute(nums):
    """Every start and every length up to n, walking around the circle."""
    n = len(nums)
    best = None
    for start in range(n):
        s = 0
        for length in range(n):
            s += nums[(start + length) % n]
            best = s if best is None else max(best, s)
    return best


def naive(nums):
    """Every start, with the best end found by max() over prefix sums of the doubled array: still
    O(n^2), but the inner loop runs in C."""
    n = len(nums)
    prefix = list(itertools.accumulate(nums + nums, initial=0))
    return max(max(prefix[i + 1 : i + n + 1]) - prefix[i] for i in range(n))


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 12)
        low, high = rng.choice([(-5, 5), (-30000, 30000), (-10000, 30000), (0, 5), (-5, -1)])
        yield ([rng.randint(low, high) for _ in range(n)],)
