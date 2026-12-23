"""Tests for Kids With the Greatest Number of Candies. Expected outputs come from solution.py,
checked against brute()."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([4, 2, 5, 1, 3], 2),
        "expect": [True, False, True, False, True],
    },
    {"name": "Example 2", "args": ([6, 6, 1], 4), "expect": [True, True, False]},
    {"name": "Example 3", "args": ([3, 8, 2, 7], 1), "expect": [False, True, False, True]},
]


def many_kids(n: int, seed: int) -> list[int]:
    """n random counts from 1 to 100, with the largest count at the very end."""
    rng = random.Random(seed)
    counts = [rng.randint(1, 99) for _ in range(n - 1)]
    return counts + [100]


HIDDEN = [
    {"name": "one kid", "args": ([7], 1), "expect": [True]},
    {"name": "two kids, smallest values", "args": ([1, 1], 1), "expect": [True, True]},
    {"name": "everyone equal", "args": ([4, 4, 4, 4], 1), "expect": [True, True, True, True]},
    {"name": "only the leader", "args": ([1, 2, 100], 50), "expect": [False, False, True]},
    {"name": "extras cover everyone", "args": ([60, 100, 75], 50), "expect": [True, True, True]},
    {"name": "exactly reaching a tie", "args": ([10, 7, 3], 3), "expect": [True, True, False]},
    {"name": "one short of a tie", "args": ([10, 6, 9], 3), "expect": [True, False, True]},
    {"name": "leader at the start", "args": ([9, 1, 2, 3, 4, 5], 5)},
    {"name": "leader at the end", "args": ([5, 4, 3, 2, 1, 9], 5)},
    {"name": "two leaders", "args": ([3, 12, 5, 12, 8], 4)},
    {"name": "increasing", "args": (list(range(1, 21)), 7)},
    {
        "name": "100 random kids",
        "args": ([rng.randint(1, 100) for rng in [random.Random(91)] for _ in range(100)], 25),
    },
    {
        "name": "15,000 kids, the leader last",
        "args": (many_kids(15_000, seed=910), 30),
        "limit_ms": 500,
    },
]


def brute(candies, extraCandies):
    """Compare each kid, with the extras, against every kid."""
    return [all(mine + extraCandies >= other for other in candies) for mine in candies]


def naive(candies, extraCandies):
    """The O(n²) slip the large test must reject: max() inside the loop rescans the list for
    every kid (at C speed, so it's the fast way to be slow)."""
    return [count + extraCandies >= max(candies) for count in candies]


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 10)
        top = rng.choice([5, 20, 100])
        yield ([rng.randint(1, top) for _ in range(n)], rng.randint(1, min(50, top)))
