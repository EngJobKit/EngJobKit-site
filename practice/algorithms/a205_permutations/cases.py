"""Tests for Permutations. The answer is a list of permutations in any order, but each
permutation's own order matters ("compare": "unordered" in problem.json).

There is no time limit: with at most 6 numbers, even building all n**n sequences and filtering
them finishes quickly, so the tests check correctness only."""

import random
from itertools import permutations

SHOWN = [
    {
        "name": "Example 1",
        "args": ([5, -2, 8],),
        "expect": [[5, -2, 8], [5, 8, -2], [-2, 5, 8], [-2, 8, 5], [8, 5, -2], [8, -2, 5]],
    },
    {"name": "Example 2", "args": ([0, 7],), "expect": [[0, 7], [7, 0]]},
    {"name": "Example 3", "args": ([4],), "expect": [[4]]},
]

HIDDEN = [
    {"name": "one negative number", "args": ([-10],), "expect": [[-10]]},
    {"name": "two negatives", "args": ([-3, -9],), "expect": [[-3, -9], [-9, -3]]},
    {"name": "the smallest and largest values", "args": ([10, -10],)},
    {"name": "zero first", "args": ([0, 1, 2],)},
    {"name": "increasing", "args": ([1, 2, 3, 4],)},
    {"name": "decreasing", "args": ([9, 6, 3, 0],)},
    {"name": "mixed signs", "args": ([3, -3, 10, -10],)},
    {"name": "five numbers", "args": ([6, -1, 3, 0, -7],)},
    {"name": "six increasing numbers, 720 permutations", "args": ([1, 2, 3, 4, 5, 6],)},
    {"name": "six numbers, mixed order", "args": ([2, -5, 9, 0, -10, 7],)},
]


def brute(nums):
    """The standard library's permutations."""
    return [list(p) for p in permutations(nums)]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield (rng.sample(range(-10, 11), rng.randint(1, 5)),)
