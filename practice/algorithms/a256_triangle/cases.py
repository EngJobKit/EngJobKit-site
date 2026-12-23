"""Tests for Triangle. Expected outputs come from solution.py, checked against brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([[3], [6, 2], [5, 9, 4], [1, 8, 7, 2]],), "expect": 11},
    {"name": "Example 2", "args": ([[1], [2, 3], [8, 9, 1], [9, 9, 9, 1]],), "expect": 6},
    {"name": "Example 3", "args": ([[-5]],), "expect": -5},
]


def random_triangle(rows: int, low: int, high: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(low, high) for _ in range(i + 1)] for i in range(rows)]


def trap(rows: int) -> list[list[int]]:
    """Cheap numbers just below the apex on the left lead into 9s; the cheapest path starts with
    a 9 and then runs down the right edge, where every number is -9."""
    out = [[0]]
    for i in range(1, rows):
        row = [9] * (i + 1)
        row[0] = -9 if i == 1 else 9
        row[-1] = 9 if i == 1 else -9
        out.append(row)
    return out


HIDDEN = [
    {"name": "two rows", "args": ([[1], [2, 3]],), "expect": 3},
    {"name": "all equal", "args": ([[5], [5, 5], [5, 5, 5], [5, 5, 5, 5]],), "expect": 20},
    {"name": "down the left edge", "args": ([[1], [1, 9], [1, 9, 9], [1, 9, 9, 9]],), "expect": 4},
    {
        "name": "down the right edge",
        "args": ([[1], [9, 1], [9, 9, 1], [9, 9, 9, 1]],),
        "expect": 4,
    },
    {"name": "all negative", "args": ([[-1], [-2, -3], [-4, -5, -6]],), "expect": -10},
    {"name": "cheap start is a trap", "args": (trap(8),)},
    {"name": "zigzag", "args": ([[0], [1, 0], [0, 1, 9], [9, 0, 1, 9], [9, 9, 0, 1, 9]],)},
    {
        "name": "extreme values",
        "args": (
            [[10000], [-10000, 10000], [10000, -10000, 10000], [-10000, 10000, -10000, 10000]],
        ),
    },
    {"name": "14 random rows", "args": (random_triangle(14, -50, 50, seed=256),)},
    # The plain recursion follows all 2^(n - 1) paths: hopeless for 120 or 200 rows. The DP
    # touches each of the n(n + 1) / 2 numbers once.
    {"name": "200 rows", "args": (random_triangle(200, -9, 9, seed=2560),), "limit_ms": 500},
    {
        "name": "120 rows across the whole range",
        "args": (random_triangle(120, -10_000, 10_000, seed=25600),),
        "limit_ms": 500,
    },
    {"name": "200 rows, the cheap start is a trap", "args": (trap(200),), "limit_ms": 500},
]


def brute(triangle):
    """Follow every path (a bit per step: straight down or down-right). Small inputs only."""
    n = len(triangle)
    best = None
    for mask in range(1 << (n - 1)):
        j = 0
        total = triangle[0][0]
        for i in range(1, n):
            j += mask >> (i - 1) & 1
            total += triangle[i][j]
        best = total if best is None else min(best, total)
    return best


def naive(triangle):
    """The recursion best(i, j) without a memo: it walks every path, 2^(n - 1) of them."""
    n = len(triangle)

    def best(i, j):
        if i == n - 1:
            return triangle[i][j]
        return triangle[i][j] + min(best(i + 1, j), best(i + 1, j + 1))

    return best(0, 0)


def random_cases(rng: random.Random):
    for _ in range(300):
        rows = rng.randint(1, 9)
        high = rng.choice([3, 50, 10_000])
        low = rng.choice([-high, 0])
        yield ([[rng.randint(low, high) for _ in range(i + 1)] for i in range(rows)],)
