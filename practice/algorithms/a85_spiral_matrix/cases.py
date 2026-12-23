"""Tests for Spiral Matrix. Expected outputs come from solution.py, checked against brute(), which
peels off the top row and turns the rest of the matrix a quarter turn, over and over.

Every approach reads each element once or a few times, so no test has a time limit: the tests
check correctness only."""

import random


def counting(rows: int, cols: int) -> list[list[int]]:
    """1, 2, 3, ... row by row, so a wrong order is easy to read in a failed test."""
    return [[r * cols + c + 1 for c in range(cols)] for r in range(rows)]


def noise(seed: int, rows: int, cols: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(-100, 100) for _ in range(cols)] for _ in range(rows)]


SHOWN = [
    {
        "name": "Example 1",
        "args": ([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7]],),
        "expect": [5, 1, 9, 11, 10, 7, 6, 3, 13, 2, 4, 8],
    },
    {
        "name": "Example 2",
        "args": ([[2, 7], [9, 4], [1, 8], [6, 3]],),
        "expect": [2, 7, 4, 8, 3, 6, 1, 9],
    },
    {"name": "Example 3", "args": ([[3], [-5], [8]],), "expect": [3, -5, 8]},
]

HIDDEN = [
    {"name": "one element", "args": ([[42]],), "expect": [42]},
    {"name": "one row", "args": ([[4, -1, 0, 7, 7]],), "expect": [4, -1, 0, 7, 7]},
    {"name": "2 x 2", "args": ([[1, 2], [3, 4]],), "expect": [1, 2, 4, 3]},
    {
        "name": "4 x 4",
        "args": (counting(4, 4),),
        "expect": [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10],
    },
    {"name": "5 x 5, ends in the centre", "args": (counting(5, 5),)},
    {
        "name": "3 x 5, the last ring is one row",
        "args": (counting(3, 5),),
        "expect": [1, 2, 3, 4, 5, 10, 15, 14, 13, 12, 11, 6, 7, 8, 9],
    },
    {
        "name": "5 x 3, the last ring is one column",
        "args": (counting(5, 3),),
        "expect": [1, 2, 3, 6, 9, 12, 15, 14, 13, 10, 7, 4, 5, 8, 11],
    },
    {"name": "2 x 6", "args": (counting(2, 6),)},
    {"name": "6 x 2", "args": (counting(6, 2),)},
    {"name": "4 x 7", "args": (counting(4, 7),)},
    {"name": "all equal", "args": ([[-3] * 4 for _ in range(3)],)},
    {"name": "random 7 x 9", "args": (noise(85, 7, 9),)},
    {"name": "random 50 x 50", "args": (noise(86, 50, 50),)},
    {"name": "1 x 50", "args": (noise(87, 1, 50),)},
    {"name": "50 x 1", "args": (noise(88, 50, 1),)},
]


def brute(matrix):
    """Take the top row, then turn what is left a quarter turn anticlockwise, so that its right
    column becomes its top row. Repeat until nothing is left."""
    matrix = [row[:] for row in matrix]
    out = []
    while matrix:
        out += matrix.pop(0)
        matrix = [list(row) for row in zip(*matrix, strict=True)][::-1]
    return out


def random_cases(rng: random.Random):
    for _ in range(200):
        rows, cols = rng.randint(1, 8), rng.randint(1, 8)
        yield ([[rng.randint(-100, 100) for _ in range(cols)] for _ in range(rows)],)
