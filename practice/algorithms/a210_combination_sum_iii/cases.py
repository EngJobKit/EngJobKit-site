"""Tests for Combination Sum III. The answer is a list of sets where neither order matters
("compare": "unordered_nested" in problem.json).

There is no time limit: the digits 1 to 9 have only 512 subsets, so every correct approach is
fast and the tests check correctness only. random_cases() covers every (k, n) allowed."""

import random
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": (2, 10), "expect": [[1, 9], [2, 8], [3, 7], [4, 6]]},
    {"name": "Example 2", "args": (4, 11), "expect": [[1, 2, 3, 5]]},
    {"name": "Example 3", "args": (3, 30), "expect": []},
]

HIDDEN = [
    {"name": "n smaller than any pair", "args": (2, 1), "expect": []},
    {"name": "the smallest pair", "args": (2, 3), "expect": [[1, 2]]},
    {"name": "the largest pair", "args": (2, 17), "expect": [[8, 9]]},
    {"name": "9 + 9 is not allowed", "args": (2, 18), "expect": []},
    {"name": "the three smallest digits", "args": (3, 6), "expect": [[1, 2, 3]]},
    {"name": "the five largest digits", "args": (5, 35), "expect": [[5, 6, 7, 8, 9]]},
    {"name": "every digit", "args": (9, 45), "expect": [[1, 2, 3, 4, 5, 6, 7, 8, 9]]},
    {"name": "nine digits, one short", "args": (9, 44), "expect": []},
    {
        "name": "eight digits: leave out the 5",
        "args": (8, 40),
        "expect": [[1, 2, 3, 4, 6, 7, 8, 9]],
    },
    {"name": "three digits, many answers", "args": (3, 15)},
    {"name": "four digits, twelve answers", "args": (4, 20)},
    {"name": "five digits, twelve answers", "args": (5, 25)},
    {"name": "the largest n", "args": (6, 60), "expect": []},
]


def brute(k, n):
    """The k-digit sets from the standard library, kept when they add up to n."""
    return [list(c) for c in combinations(range(1, 10), k) if sum(c) == n]


def random_cases(rng: random.Random):
    """Every input the constraints allow (480 of them): no need to sample."""
    for k in range(2, 10):
        for n in range(1, 61):
            yield (k, n)
