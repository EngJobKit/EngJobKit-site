"""Tests for Minimum Path Sum. Expected outputs come from solution.py, checked against brute(),
which adds up every walk, on every small case and on random ones.

The time-limited tests defeat the recursion without a memo (naive() below), which follows every
walk: a 100 x 100 grid has about 10^58 of them."""

import random
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": ([[2, 1, 7, 3], [4, 8, 9, 1], [3, 1, 2, 2]],), "expect": 14},
    {"name": "Example 2", "args": ([[4, 0, 7]],), "expect": 11},
    {"name": "Example 3", "args": ([[5, 9], [0, 3]],), "expect": 8},
]


def random_grid(seed: int, rows: int, cols: int, top: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(0, top) for _ in range(cols)] for _ in range(rows)]


def staircase(size: int) -> list[list[int]]:
    """200 everywhere except a staircase of zeros from corner to corner: right, down, right..."""
    grid = [[200] * size for _ in range(size)]
    for i in range(size):
        grid[i][i] = 0
        if i + 1 < size:
            grid[i][i + 1] = 0
    return grid


def cheap_first_steps(size: int) -> list[list[int]]:
    """A row of 1s along the top leads only into 9s. The cheap walk goes down the column of 2s on
    the left, where the first step looks worse, then along a bottom row of 0s."""
    grid = [[9] * size for _ in range(size)]
    grid[0][1 : size - 1] = [1] * (size - 2)
    for r in range(size):
        grid[r][0] = 2
    grid[size - 1][1:] = [0] * (size - 1)
    return grid


HIDDEN = [
    {"name": "one cell", "args": ([[7]],), "expect": 7},
    {"name": "one cell worth 0", "args": ([[0]],), "expect": 0},
    {"name": "one column", "args": ([[3], [1], [4], [1], [5]],), "expect": 14},
    {"name": "all zeros", "args": ([[0, 0, 0], [0, 0, 0]],), "expect": 0},
    {"name": "all equal", "args": ([[200] * 7 for _ in range(6)],), "expect": 2400},
    {"name": "a staircase of zeros", "args": (staircase(8),), "expect": 0},
    {
        "name": "cheap first steps lead into a costly band",
        "args": (cheap_first_steps(7),),
        "expect": 14,
    },
    {"name": "the right edge is the cheapest", "args": ([[1, 1, 1], [9, 9, 1], [9, 9, 1]],)},
    {"name": "a tall thin grid", "args": (random_grid(5, 9, 2, 20),)},
    {"name": "one long row", "args": (random_grid(6, 1, 200, 200),)},
    {"name": "one long column", "args": (random_grid(7, 200, 1, 200),)},
    {"name": "random 5 x 6", "args": (random_grid(8, 5, 6, 9),)},
    # The plain recursion follows every walk; the table needs one pass.
    {
        "name": "100 x 100, values up to 200",
        "args": (random_grid(9, 100, 100, 200),),
        "limit_ms": 500,
    },
    {"name": "200 x 200, small values", "args": (random_grid(10, 200, 200, 9),), "limit_ms": 500},
]


def brute(grid):
    """Every walk is a choice of which of the m + n - 2 steps go down (small grids only)."""
    rows, cols = len(grid), len(grid[0])
    steps = rows + cols - 2
    best = None
    for downs in combinations(range(steps), rows - 1):
        r = c = 0
        total = grid[0][0]
        down_at = set(downs)
        for k in range(steps):
            if k in down_at:
                r += 1
            else:
                c += 1
            total += grid[r][c]
        best = total if best is None else min(best, total)
    return best


def naive(grid):
    """The right recursion, from the bottom-right corner back, but without a memo."""

    def cheapest(r, c):
        if r == 0 and c == 0:
            return grid[0][0]
        options = []
        if r > 0:
            options.append(cheapest(r - 1, c))
        if c > 0:
            options.append(cheapest(r, c - 1))
        return grid[r][c] + min(options)

    return cheapest(len(grid) - 1, len(grid[0]) - 1)


def random_cases(rng: random.Random):
    for _ in range(200):
        rows, cols = rng.randint(1, 5), rng.randint(1, 5)
        top = rng.choice([1, 9, 200])
        yield ([[rng.randint(0, top) for _ in range(cols)] for _ in range(rows)],)
