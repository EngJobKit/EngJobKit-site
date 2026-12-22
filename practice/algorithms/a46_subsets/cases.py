"""Tests for Subsets. The answer is a list of subsets where neither order matters ("compare":
"unordered_nested" in problem.json).

The time-limited tests defeat naive(), which picks any unused element at each step and throws
away the repeats: 12 elements have 4,096 subsets but about 1.3 billion ordered selections."""

import random
from itertools import combinations

SHOWN = [
    {
        "name": "Example 1",
        "args": ([3, 8, 5],),
        "expect": [[], [3], [3, 8], [3, 8, 5], [3, 5], [8], [8, 5], [5]],
    },
    {"name": "Example 2", "args": ([-4],), "expect": [[], [-4]]},
]

HIDDEN = [
    {"name": "no numbers", "args": ([],), "expect": [[]]},
    {"name": "two numbers", "args": ([2, 1],), "expect": [[], [1], [2], [1, 2]]},
    {"name": "only zero", "args": ([0],), "expect": [[], [0]]},
    {"name": "zero and its neighbours", "args": ([0, -1, 1],)},
    {"name": "increasing", "args": ([1, 2, 3, 4],)},
    {"name": "decreasing", "args": ([9, 7, 4, 2, 0],)},
    {"name": "all negative", "args": ([-3, -8, -1, -100],)},
    {"name": "largest and smallest values", "args": ([100, -100, 0, 99, -99],)},
    {"name": "six numbers, mixed order", "args": ([6, -2, 11, 0, -7, 3],)},
    {"name": "eight numbers", "args": ([5, 1, 8, 3, 7, 2, 6, 4],)},
    {"name": "12 numbers, 4,096 subsets", "args": (list(range(12)),), "limit_ms": 500},
    {
        "name": "12 numbers, mixed signs",
        "args": ([4, -1, 7, 0, 9, -5, 2, 8, -3, 6, 1, 5],),
        "limit_ms": 500,
    },
]


def brute(nums):
    """The subsets of each size, from the standard library."""
    return [list(c) for size in range(len(nums) + 1) for c in combinations(nums, size)]


def naive(nums):
    """Choose any unused element at each step, and keep one copy of each selection."""
    found = set()
    path = []

    def build():
        found.add(tuple(sorted(path)))
        for x in nums:
            if x not in path:
                path.append(x)
                build()
                path.pop()

    build()
    return [list(s) for s in found]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield (rng.sample(range(-9, 10), rng.randint(0, 7)),)
