"""Tests for Unique Paths. Expected outputs come from solution.py, checked against brute().

Every answer stays at or below 2 * 10^9, as the statement promises. The plain recursion makes
about two calls per route, so the time-limited tests (hundreds of millions of routes) reject it."""

import math
import random

SHOWN = [
    {"name": "Example 1", "args": (3, 4), "expect": 10},
    {"name": "Example 2", "args": (1, 6), "expect": 1},
    {"name": "Example 3", "args": (4, 2), "expect": 4},
]

HIDDEN = [
    {"name": "one cell: already there", "args": (1, 1), "expect": 1},
    {"name": "one column", "args": (100, 1), "expect": 1},
    {"name": "one row of 100", "args": (1, 100), "expect": 1},
    {"name": "two rows", "args": (2, 100), "expect": 100},
    {"name": "3 x 3", "args": (3, 3), "expect": 6},
    {"name": "tall and narrow", "args": (9, 5), "expect": 495},
    {"name": "short and wide", "args": (5, 9), "expect": 495},
    {"name": "10 x 10", "args": (10, 10), "expect": 48620},
    {"name": "three rows of 100", "args": (3, 100), "expect": 5050},
    # About two calls per route without a memo: none of these finish in time.
    {"name": "17 x 17", "args": (17, 17), "expect": 601080390, "limit_ms": 500},
    {"name": "100 rows, 7 columns", "args": (100, 7), "expect": 1609344100, "limit_ms": 500},
    {"name": "8 x 69: the most routes", "args": (8, 69), "expect": 1984829850, "limit_ms": 500},
]


def brute(m, n):
    """Choose which m - 1 of the m + n - 2 moves go down; the rest go right."""
    return math.comb(m + n - 2, m - 1)


def naive(m, n):
    """The plain recursion without a memo: about two calls per route."""

    def paths(r, c):
        if r == 0 or c == 0:
            return 1  # the top row or the left column: a straight line
        return paths(r - 1, c) + paths(r, c - 1)

    return paths(m - 1, n - 1)


def random_cases(rng: random.Random):
    for _ in range(200):
        yield rng.randint(1, 15), rng.randint(1, 15)
