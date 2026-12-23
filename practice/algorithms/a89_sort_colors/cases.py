"""Tests for Sort Colors. The method sorts nums in place and returns nothing; the test reads nums
after the call ("check": "arg0" in problem.json). Expected lists come from solution.py, checked
against brute(), which is sorted().

Every reasonable approach (counting then rewriting, one-pass partitioning, even the library sort
on 300 values) finishes at once, so no test has a time limit: the tests check correctness only."""

import random


def mixed(seed: int, n: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, 2) for _ in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([1, 2, 0, 2, 1, 0, 0],), "expect": [0, 0, 0, 1, 1, 2, 2]},
    {"name": "Example 2", "args": ([2, 2, 1],), "expect": [1, 2, 2]},
    {"name": "Example 3", "args": ([0, 1, 0, 1],), "expect": [0, 0, 1, 1]},
]

HIDDEN = [
    {"name": "a single 2", "args": ([2],), "expect": [2]},
    {"name": "a single 0", "args": ([0],), "expect": [0]},
    {"name": "two, reversed", "args": ([2, 0],), "expect": [0, 2]},
    {"name": "all 1s", "args": ([1, 1, 1, 1],), "expect": [1, 1, 1, 1]},
    {"name": "all 2s", "args": ([2, 2, 2],), "expect": [2, 2, 2]},
    {"name": "already sorted", "args": ([0, 0, 1, 1, 1, 2],), "expect": [0, 0, 1, 1, 1, 2]},
    {"name": "reverse sorted", "args": ([2, 2, 1, 1, 0, 0],), "expect": [0, 0, 1, 1, 2, 2]},
    {"name": "no 1s", "args": ([2, 0, 2, 0, 0, 2],), "expect": [0, 0, 0, 2, 2, 2]},
    {"name": "2 first, 0 last", "args": ([2, 1, 1, 1, 0],), "expect": [0, 1, 1, 1, 2]},
    {
        # A swap with high brings back a 0 that must still be examined.
        "name": "2s that swap with 0s",
        "args": ([2, 0, 2, 0, 1, 0],),
        "expect": [0, 0, 0, 1, 2, 2],
    },
    {"name": "alternating", "args": ([0, 1, 2] * 5,)},
    {"name": "random 300", "args": (mixed(89, 300),)},
    {"name": "300, reverse sorted", "args": ([2] * 100 + [1] * 100 + [0] * 100,)},
]


def brute(nums):
    return sorted(nums)


def random_cases(rng: random.Random):
    for _ in range(200):
        values = rng.choice(((0, 1, 2), (0, 2), (1, 2), (0, 1), (2,)))
        yield ([rng.choice(values) for _ in range(rng.randint(1, 12))],)
