"""Tests for Increasing Triplet Subsequence. Expected outputs come from solution.py, checked against
brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([5, 1, 6, 2, 7],), "expect": True},
    {"name": "Example 2", "args": ([3, 4, 1, 2],), "expect": False},
    {"name": "Example 3", "args": ([4, 5, 1, 0, 6],), "expect": True},
]

# -(2**31) itself would make the Java and C++ starter code take nums as 64-bit values (the
# harness widens any value whose absolute value doesn't fit in an int), so the low extreme here
# is one above it.
LOW, INT_MAX = -(2**31) + 1, 2**31 - 1


def two_falling(n: int, seed: int) -> list[int]:
    """Two non-increasing sequences shuffled together. An increasing subsequence can take at most
    one value from each, so there is no triple, yet increasing pairs are everywhere: checking
    each middle against the values on both sides does all its work at every index."""
    rng = random.Random(seed)
    high = sorted((rng.randint(0, 99) for _ in range(n // 2)), reverse=True)
    low = sorted((rng.randint(-99, 60) for _ in range(n - n // 2)), reverse=True)
    out, i, j = [], 0, 0
    while i < len(high) or j < len(low):
        if j == len(low) or (i < len(high) and rng.random() < 0.5):
            out.append(high[i])
            i += 1
        else:
            out.append(low[j])
            j += 1
    return out


def triple_at_the_end(n: int, seed: int) -> list[int]:
    """5, then falling values from 10 to 99, then -7, -3, 1: the only triples are in the last
    three values. Each value in the middle has 5 before it but nothing larger after it."""
    rng = random.Random(seed)
    middle = sorted((rng.randint(10, 99) for _ in range(n - 4)), reverse=True)
    return [5, *middle, -7, -3, 1]


HIDDEN = [
    {"name": "one value", "args": ([1],), "expect": False},
    {"name": "two values", "args": ([1, 2],), "expect": False},
    {"name": "three increasing", "args": ([1, 2, 3],), "expect": True},
    {"name": "three, not increasing", "args": ([1, 3, 2],), "expect": False},
    {"name": "all equal", "args": ([2, 2, 2, 2],), "expect": False},
    {"name": "equal third value", "args": ([1, 2, 2],), "expect": False},
    {"name": "duplicates, then a triple", "args": ([1, 1, 2, 2, 3],), "expect": True},
    {"name": "strictly decreasing", "args": ([9, 8, 7, 6, 5],), "expect": False},
    {"name": "second gets lower", "args": ([2, 5, 3, 4],), "expect": True},
    {"name": "triple at the start", "args": ([1, 2, 3, 0, 0, 0],), "expect": True},
    {"name": "new first after the pair", "args": ([6, 7, 1, 8],), "expect": True},
    {"name": "zigzag with no triple", "args": ([5, 6, 3, 4, 1, 2],), "expect": False},
    {"name": "int extremes, increasing", "args": ([LOW, 0, INT_MAX],), "expect": True},
    {"name": "INT_MAX repeated", "args": ([1, INT_MAX, INT_MAX],), "expect": False},
    {
        "name": "20,000 values, no triple",
        "args": (two_falling(20_000, seed=96),),
        "expect": False,
        "limit_ms": 500,
    },
    {
        "name": "20,000 values, triple only at the end",
        "args": (triple_at_the_end(20_000, seed=961),),
        "expect": True,
        "limit_ms": 500,
    },
]


def brute(nums):
    """Every triple of indices: O(n³)."""
    n = len(nums)
    return any(
        nums[i] < nums[j] < nums[k]
        for i in range(n)
        for j in range(i + 1, n)
        for k in range(j + 1, n)
    )


def naive(nums):
    """The O(n²) approach the large tests must reject: try each middle index, with the smallest
    value to its left and the largest to its right recomputed by min() and max() each time."""
    return any(min(nums[:j]) < nums[j] < max(nums[j + 1 :]) for j in range(1, len(nums) - 1))


def random_cases(rng: random.Random):
    for _ in range(300):
        top = rng.choice([2, 4, 9])
        yield ([rng.randint(-top, top) for _ in range(rng.randint(1, 9))],)
