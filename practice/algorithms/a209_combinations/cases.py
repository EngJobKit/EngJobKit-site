"""Tests for Combinations. The answer is a list of combinations where neither order matters
("compare": "unordered_nested" in problem.json).

The time-limited tests have n = 24 and k close to n: a handful of combinations, but naive(), the
same search without the bound on the next number, makes about 16.8 million calls on them."""

import random
from itertools import combinations

SHOWN = [
    {
        "name": "Example 1",
        "args": (4, 3),
        "expect": [[1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 4]],
    },
    {"name": "Example 2", "args": (5, 1), "expect": [[1], [2], [3], [4], [5]]},
    {"name": "Example 3", "args": (3, 3), "expect": [[1, 2, 3]]},
]

HIDDEN = [
    {"name": "n = 1", "args": (1, 1), "expect": [[1]]},
    {"name": "two of two", "args": (2, 2), "expect": [[1, 2]]},
    {"name": "one of two", "args": (2, 1), "expect": [[1], [2]]},
    {"name": "pairs from 1 to 5", "args": (5, 2)},
    {"name": "half of 8", "args": (8, 4)},
    {"name": "all but one of 9", "args": (9, 8)},
    {"name": "half of 12", "args": (12, 6)},
    {"name": "pairs from 1 to 24", "args": (24, 2)},
    {"name": "three of 20", "args": (20, 3)},
    {"name": "17 of 20", "args": (20, 17)},
    {"name": "all 24 numbers", "args": (24, 24), "limit_ms": 500},
    {"name": "22 of 24", "args": (24, 22), "limit_ms": 500},
]


def brute(n, k):
    """The standard library's combinations."""
    return [list(c) for c in combinations(range(1, n + 1), k)]


def naive(n, k):
    """The start-index search without the bound: it records at size k, but tries every next
    number up to n, so paths that can no longer reach k numbers are explored to the end."""
    out = []
    path = []

    def backtrack(start):
        if len(path) == k:
            out.append(path[:])
            return
        for x in range(start, n + 1):
            path.append(x)
            backtrack(x + 1)
            path.pop()

    backtrack(1)
    return out


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 10)
        yield (n, rng.randint(1, n))
