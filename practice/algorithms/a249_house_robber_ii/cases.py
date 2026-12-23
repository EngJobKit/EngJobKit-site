"""Tests for House Robber II. Expected outputs come from solution.py, checked against brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 6, 4],), "expect": 6},
    {"name": "Example 2", "args": ([5, 1, 1, 5],), "expect": 6},
    {"name": "Example 3", "args": ([6, 1, 2, 7, 5, 3, 4],), "expect": 16},
]


def randoms(n: int, low: int, high: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]


HIDDEN = [
    {"name": "one house", "args": ([7],), "expect": 7},
    {"name": "two houses", "args": ([2, 9],), "expect": 9},
    {"name": "three equal houses", "args": ([5, 5, 5],), "expect": 5},
    {"name": "every house empty", "args": ([0, 0, 0, 0],), "expect": 0},
    {"name": "the two richest are the ends", "args": ([9, 1, 2, 1, 9],), "expect": 11},
    {"name": "straight-street answer uses both ends", "args": ([2, 7, 9, 3, 1],), "expect": 11},
    {"name": "odd ring, alternating", "args": ([10, 0, 10, 0, 10],), "expect": 20},
    {"name": "even ring, alternating", "args": ([10, 0, 10, 0, 10, 0],), "expect": 30},
    {"name": "increasing amounts", "args": ([1, 2, 3, 4, 5, 6, 7, 8],), "expect": 20},
    {"name": "best plan leaves out the first house", "args": ([1, 8, 1, 1, 8, 1, 1, 8],)},
    # The plain recursion makes about 1.6^n calls per street: 100 houses never finish.
    {
        "name": "100 random houses",
        "args": (randoms(100, 0, 1000, seed=249),),
        "limit_ms": 500,
    },
    {
        "name": "100 houses at the maximum",
        "args": ([1000] * 100,),
        "expect": 50_000,
        "limit_ms": 500,
    },
    {
        "name": "99 houses, rob every other but not both ends",
        "args": ([1000, 0] * 49 + [1000],),
        "expect": 49_000,
        "limit_ms": 500,
    },
]


def brute(nums):
    """Try every set of houses (a bit mask) with no two neighbours on the ring (small inputs)."""
    n = len(nums)
    if n == 1:
        return nums[0]
    best = 0
    for mask in range(1 << n):
        ends = mask & 1 and mask >> (n - 1) & 1  # the first and last houses are neighbours
        if mask & (mask >> 1) == 0 and not ends:
            best = max(best, sum(nums[i] for i in range(n) if mask >> i & 1))
    return best


def naive(nums):
    """The rob-or-skip recursion on the ring, without a memo: exponential."""
    n = len(nums)
    if n == 1:
        return nums[0]

    def best(i, took_first):
        if i >= n or (i == n - 1 and took_first):
            return 0
        rob = nums[i] + best(i + 2, took_first or i == 0)
        return max(rob, best(i + 1, took_first))

    return best(0, False)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 12)
        high = rng.choice([5, 1000])
        yield ([rng.randint(0, high) for _ in range(n)],)
