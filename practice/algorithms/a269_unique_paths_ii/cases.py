"""Tests for Unique Paths II. Expected outputs come from solution.py, checked against brute(),
which walks every path, on every small case and on random ones.

Every test keeps the number of paths to every cell at most 2 * 10^9, as the statement promises,
so 32-bit counts never overflow. The time-limited tests defeat the recursion without a memo
(naive() below), which counts paths one at a time: each of them has over a billion."""

import random
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": ([[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]],), "expect": 4},
    {"name": "Example 2", "args": ([[0, 1, 0], [0, 1, 0], [0, 0, 0]],), "expect": 1},
    {"name": "Example 3", "args": ([[0, 0], [0, 1]],), "expect": 0},
]


def open_grid(rows: int, cols: int) -> list[list[int]]:
    return [[0] * cols for _ in range(rows)]


def capped_grid(seed: int, rows: int, cols: int, density: float) -> list[list[int]]:
    """Random obstacles, plus an obstacle wherever a cell's count would pass 10^9, so the end
    (the sum of two such cells) has at most 2 * 10^9 paths and no count ever overflows."""
    rng = random.Random(seed)
    grid = open_grid(rows, cols)
    ways = open_grid(rows, cols)
    for r in range(rows):
        for c in range(cols):
            start, end = (r, c) == (0, 0), (r, c) == (rows - 1, cols - 1)
            if not (start or end) and rng.random() < density:
                grid[r][c] = 1
                continue
            count = 1 if start else (ways[r - 1][c] if r else 0) + (ways[r][c - 1] if c else 0)
            if count > 10**9 and not end:
                grid[r][c] = 1
                continue
            ways[r][c] = count
    return grid


def anti_diagonal(size: int) -> list[list[int]]:
    """A wall from the top-right corner to the bottom-left one: nothing gets past it."""
    grid = open_grid(size, size)
    for i in range(size):
        grid[i][size - 1 - i] = 1
    return grid


HIDDEN = [
    {"name": "one open cell", "args": ([[0]],), "expect": 1},
    {"name": "one obstacle", "args": ([[1]],), "expect": 0},
    {"name": "the start is blocked", "args": ([[1, 0], [0, 0]],), "expect": 0},
    {"name": "one open row", "args": ([[0] * 9],), "expect": 1},
    {"name": "one row with an obstacle", "args": ([[0, 0, 1, 0]],), "expect": 0},
    {"name": "one column with an obstacle", "args": ([[0], [1], [0]],), "expect": 0},
    {"name": "an obstacle in the first row", "args": ([[0, 1, 0, 0], [0, 0, 0, 0]],), "expect": 1},
    {"name": "an obstacle in the first column", "args": ([[0, 0], [1, 0], [0, 0]],), "expect": 1},
    {"name": "a wall nothing gets past", "args": (anti_diagonal(6),), "expect": 0},
    {"name": "open 6 x 7", "args": (open_grid(6, 7),), "expect": 462},
    {"name": "random 6 x 6", "args": (capped_grid(2, 6, 6, 0.25),), "expect": 18},
    # Over a billion paths each: counting them one at a time never finishes.
    {
        "name": "open 17 x 18",
        "args": (open_grid(17, 18),),
        "expect": 1_166_803_110,
        "limit_ms": 500,
    },
    {
        "name": "100 x 100 with obstacles",
        "args": (capped_grid(22, 100, 100, 0.2),),
        "limit_ms": 500,
    },
    {"name": "100 x 40 with obstacles", "args": (capped_grid(5, 100, 40, 0.1),), "limit_ms": 500},
]


def brute(obstacleGrid):
    """Try every order of the moves (which of them go down) and walk it (small grids only)."""
    rows, cols = len(obstacleGrid), len(obstacleGrid[0])
    steps = rows + cols - 2
    count = 0
    for downs in combinations(range(steps), rows - 1):
        r = c = 0
        ok = obstacleGrid[0][0] == 0
        down_at = set(downs)
        for k in range(steps):
            if not ok:
                break
            if k in down_at:
                r += 1
            else:
                c += 1
            ok = obstacleGrid[r][c] == 0
        count += ok
    return count


def naive(obstacleGrid):
    """The right recursion, from the bottom-right corner back, but without a memo."""

    def paths(r, c):
        if r < 0 or c < 0 or obstacleGrid[r][c] == 1:
            return 0
        if r == 0 and c == 0:
            return 1
        return paths(r - 1, c) + paths(r, c - 1)

    return paths(len(obstacleGrid) - 1, len(obstacleGrid[0]) - 1)


def random_cases(rng: random.Random):
    for _ in range(200):
        rows, cols = rng.randint(1, 6), rng.randint(1, 6)
        density = rng.choice([0.0, 0.15, 0.3, 0.5])
        yield ([[int(rng.random() < density) for _ in range(cols)] for _ in range(rows)],)
