"""Tests for Rotate Image. The method rotates matrix in place and returns nothing; the test reads
matrix after the call ("check": "arg0" in problem.json). Expected matrices come from solution.py,
checked against brute(), which builds the rotated matrix separately.

Every approach moves each of the n * n values once or twice (the in-place ones only save the
copy's memory), so no test has a time limit: the tests check correctness only."""

import random


def counting(n: int) -> list[list[int]]:
    """1, 2, 3, ... row by row, so a misplaced value is easy to spot in a failed test."""
    return [[r * n + c + 1 for c in range(n)] for r in range(n)]


def noise(seed: int, n: int, low: int = -1000, high: int = 1000) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(low, high) for _ in range(n)] for _ in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([[1, 2], [3, 4]],), "expect": [[3, 1], [4, 2]]},
    {
        "name": "Example 2",
        "args": ([[7, 0, 3], [5, 9, 2], [8, 6, 4]],),
        "expect": [[8, 5, 7], [6, 9, 0], [4, 2, 3]],
    },
    {
        "name": "Example 3",
        "args": ([[10, -1, 4, 6], [3, 8, -5, 0], [2, 2, 7, 1], [-9, 5, 3, 11]],),
        "expect": [[-9, 2, 3, 10], [5, 2, 8, -1], [3, 7, -5, 4], [11, 1, 0, 6]],
    },
]

HIDDEN = [
    {"name": "1 x 1", "args": ([[-7]],), "expect": [[-7]]},
    {"name": "2 x 2, negatives", "args": ([[-1, -2], [-3, -4]],), "expect": [[-3, -1], [-4, -2]]},
    {
        "name": "3 x 3 counting",
        "args": (counting(3),),
        "expect": [[7, 4, 1], [8, 5, 2], [9, 6, 3]],
    },
    {"name": "4 x 4 counting", "args": (counting(4),)},
    {"name": "5 x 5 counting", "args": (counting(5),)},
    {"name": "6 x 6 counting", "args": (counting(6),)},
    {"name": "all equal", "args": ([[5] * 4 for _ in range(4)],)},
    {
        "name": "symmetric: the transpose alone changes nothing",
        "args": ([[1, 2, 3], [2, 4, 5], [3, 5, 6]],),
        "expect": [[3, 2, 1], [5, 4, 2], [6, 5, 3]],
    },
    {
        "name": "identity",
        "args": ([[int(r == c) for c in range(4)] for r in range(4)],),
        "expect": [[int(r + c == 3) for c in range(4)] for r in range(4)],
    },
    {"name": "extreme values", "args": ([[1000, -1000], [-1000, 1000]],)},
    {"name": "random 7 x 7, repeated values", "args": (noise(86, 7, 0, 3),)},
    {"name": "random 20 x 20", "args": (noise(87, 20),)},
]


def brute(matrix):
    """Read the columns bottom to top: column c, read upwards, is row c of the rotated matrix."""
    n = len(matrix)
    return [[matrix[n - 1 - r][c] for r in range(n)] for c in range(n)]


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 8)
        yield ([[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(n)],)
