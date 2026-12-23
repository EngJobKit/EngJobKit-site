"""Tests for Set Matrix Zeroes. The method changes matrix in place and returns nothing; the test
reads matrix after the call ("check": "arg0" in problem.json). Expected matrices come from
solution.py, checked against brute(), which notes the rows and columns to clear in two sets.

Every approach is O(m * n) time (they differ in the extra memory they use), so no test has a time
limit: the tests check correctness only."""

import random

BIG = 10**9


def sprinkle(seed: int, rows: int, cols: int, zeros: int) -> list[list[int]]:
    """Random values from 1 to 99 with `zeros` cells set to 0."""
    rng = random.Random(seed)
    matrix = [[rng.randint(1, 99) for _ in range(cols)] for _ in range(rows)]
    for _ in range(zeros):
        matrix[rng.randrange(rows)][rng.randrange(cols)] = 0
    return matrix


SHOWN = [
    {
        "name": "Example 1",
        "args": ([[3, 8, 1, 6], [4, 0, 2, 7], [9, 5, 7, 3]],),
        "expect": [[3, 0, 1, 6], [0, 0, 0, 0], [9, 0, 7, 3]],
    },
    {
        "name": "Example 2",
        "args": ([[5, 2, 8, 1], [9, 0, 3, 4], [6, 7, 1, 0]],),
        "expect": [[5, 0, 8, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
    },
    {
        "name": "Example 3",
        "args": ([[7, 3, 0], [2, 1, 6], [0, 4, 9], [5, 8, 2]],),
        "expect": [[0, 0, 0], [0, 1, 0], [0, 0, 0], [0, 8, 0]],
    },
]

HIDDEN = [
    {"name": "1 x 1 zero", "args": ([[0]],), "expect": [[0]]},
    {"name": "1 x 1 non-zero", "args": ([[-4]],), "expect": [[-4]]},
    {"name": "one row", "args": ([[6, 0, 2, 9]],), "expect": [[0, 0, 0, 0]]},
    {"name": "one column", "args": ([[6], [1], [0], [9]],), "expect": [[0], [0], [0], [0]]},
    {"name": "no zeros", "args": ([[1, 2, 3], [4, 5, 6]],), "expect": [[1, 2, 3], [4, 5, 6]]},
    {"name": "all zeros", "args": ([[0, 0], [0, 0], [0, 0]],)},
    {
        "name": "a zero in the top-left corner only",
        "args": ([[0, 2, 3], [4, 5, 6], [7, 8, 9]],),
        "expect": [[0, 0, 0], [0, 5, 6], [0, 8, 9]],
    },
    {
        "name": "a zero in the top row only",
        "args": ([[1, 0, 3], [4, 5, 6], [7, 8, 9]],),
        "expect": [[0, 0, 0], [4, 0, 6], [7, 0, 9]],
    },
    {
        "name": "a zero in the left column only",
        "args": ([[1, 2, 3], [0, 5, 6], [7, 8, 9]],),
        "expect": [[0, 2, 3], [0, 0, 0], [0, 8, 9]],
    },
    {
        "name": "a zero in the bottom-right corner",
        "args": ([[1, 2, 3], [4, 5, 6], [7, 8, 0]],),
        "expect": [[1, 2, 0], [4, 5, 0], [0, 0, 0]],
    },
    {
        "name": "two zeros in one row",
        "args": ([[1, 2, 3, 4], [5, 0, 7, 0], [9, 1, 2, 3]],),
        "expect": [[1, 0, 3, 0], [0, 0, 0, 0], [9, 0, 2, 0]],
    },
    {
        "name": "extreme values and negatives",
        "args": ([[BIG, -1, -BIG], [-1, 0, BIG], [5, -BIG, -1]],),
        "expect": [[BIG, 0, -BIG], [0, 0, 0], [5, 0, -1]],
    },
    {"name": "a diagonal of zeros", "args": ([[int(r != c) for c in range(5)] for r in range(5)],)},
    {"name": "random 15 x 20, a few zeros", "args": (sprinkle(87, 15, 20, 4),)},
    {"name": "random 120 x 120, sparse zeros", "args": (sprinkle(88, 120, 120, 25),)},
]


def brute(matrix):
    """Collect the rows and columns that hold a zero, then clear them."""
    zero_rows = {r for r, row in enumerate(matrix) if 0 in row}
    zero_cols = {c for row in matrix for c, v in enumerate(row) if v == 0}
    return [
        [0 if r in zero_rows or c in zero_cols else v for c, v in enumerate(row)]
        for r, row in enumerate(matrix)
    ]


def random_cases(rng: random.Random):
    for _ in range(200):
        rows, cols = rng.randint(1, 6), rng.randint(1, 6)
        chance = rng.choice((0.0, 0.1, 0.2, 0.4))
        yield (
            [
                [0 if rng.random() < chance else rng.randint(-9, 9) or 1 for _ in range(cols)]
                for _ in range(rows)
            ],
        )
