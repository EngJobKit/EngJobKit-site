"""Tests for Equal Row and Column Pairs. Expected outputs come from solution.py, checked against
brute(), which compares every row with every column.

There is no time-limited test. With n <= 200 the comparison of every row with every column is at
most 8 million element checks, and Python's list comparison does them in C in a few milliseconds
(it stops at the first difference, and the largest input that fits in a test is smaller still),
so no limit separates it from the O(n^2) hash solution. The tests check correctness only."""

import random


def noise(seed: int, n: int, high: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(1, high) for _ in range(n)] for _ in range(n)]


def symmetric(seed: int, n: int, high: int) -> list[list[int]]:
    """grid[r][c] == grid[c][r]: every row equals the column with its index (and maybe more)."""
    grid = noise(seed, n, high)
    for r in range(n):
        for c in range(r):
            grid[r][c] = grid[c][r]
    return grid


def repeated(seed: int, n: int, distinct: int) -> list[list[int]]:
    """A symmetric grid built from only `distinct` different rows, so most rows have duplicates
    and each matching column pairs with many rows."""
    rng = random.Random(seed)
    kind = [rng.randrange(distinct) for _ in range(n)]
    # grid[r][c] depends only on the kinds of r and c, so rows of the same kind are equal, and
    # the grid is symmetric because the table is.
    table = [[0] * distinct for _ in range(distinct)]
    for a in range(distinct):
        for b in range(a, distinct):
            table[a][b] = table[b][a] = rng.randint(1, 9)
    return [[table[kind[r]][kind[c]] for c in range(n)] for r in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([[2, 7, 4], [7, 1, 9], [4, 9, 5]],), "expect": 3},
    {"name": "Example 2", "args": ([[1, 2, 1], [2, 2, 2], [1, 2, 1]],), "expect": 5},
    {"name": "Example 3", "args": ([[5, 1, 5], [9, 3, 1], [2, 8, 5]],), "expect": 1},
]

HIDDEN = [
    {"name": "1 x 1", "args": ([[8]],), "expect": 1},
    {"name": "no pairs", "args": ([[3, 1], [2, 5]],), "expect": 0},
    {"name": "all equal", "args": ([[4] * 5 for _ in range(5)],), "expect": 25},
    {
        "name": "identity matrix",
        "args": ([[int(r == c) for c in range(6)] for r in range(6)],),
        "expect": 6,
    },
    {
        # Joined into strings without a separator, row [1, 11] and column [11, 1] both read "111".
        "name": "rows that run together without a separator",
        "args": ([[1, 11], [11, 1]],),
        "expect": 2,
    },
    {
        "name": "row 0 and column 0 differ only in the last value",
        "args": ([[1, 2, 3], [2, 5, 6], [4, 6, 7]],),
        "expect": 1,
    },
    {"name": "a row matching a column further right", "args": ([[9, 9, 1], [9, 9, 2], [1, 2, 3]],)},
    {
        "name": "large values",
        "args": ([[100000, 1], [1, 100000]],),
        "expect": 2,
    },
    {"name": "random 10 x 10, values 1 to 2", "args": (noise(88, 10, 2),)},
    {"name": "symmetric 60 x 60", "args": (symmetric(89, 60, 100000),)},
    {"name": "150 x 150, six distinct rows", "args": (repeated(90, 150, 6),)},
    {"name": "random 150 x 150", "args": (noise(91, 150, 9),)},
]


def brute(grid):
    """Compare every row with every column, element by element."""
    n = len(grid)
    return sum(all(grid[r][k] == grid[k][c] for k in range(n)) for r in range(n) for c in range(n))


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 6)
        high = rng.choice((1, 2, 3, 9))
        grid = [[rng.randint(1, high) for _ in range(n)] for _ in range(n)]
        if rng.random() < 0.4:  # symmetric grids have plenty of pairs
            for r in range(n):
                for c in range(r):
                    grid[r][c] = grid[c][r]
        yield (grid,)
