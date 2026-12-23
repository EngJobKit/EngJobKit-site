"""Tests for 01 Matrix. Expected outputs come from solution.py, checked against brute() (the
smallest Manhattan distance to any 0: with no walls, that is the length of a shortest path) on
every small case and on random ones.

The time-limited tests defeat a separate breadth-first search from every 1 to its nearest 0
(naive() below): with the 0s along the top edge or in one corner of a 100 x 100 matrix, the
searches from far-away cells each explore thousands of cells. The 0s in the top ten rows also
defeat comparing every 1 with every 0 (9 million pairs), and the single 0 in the bottom-right
corner defeats relaxing the matrix pass after pass, top-left to bottom-right, until nothing
changes: each pass carries a distance only one cell up or left, so it takes about 200 passes of
10,000 cells."""

import random
from collections import deque


def rows(*lines):
    """["011", "110"] -> [[0, 1, 1], [1, 1, 0]]: matrices are easier to read as text."""
    return [[int(ch) for ch in line] for line in lines]


def corner_zero(m, n):
    grid = [[1] * n for _ in range(m)]
    grid[0][0] = 0
    return grid


def checkerboard(n):
    return [[(r + c) % 2 for c in range(n)] for r in range(n)]


def zero_border(n):
    return [[0 if r in (0, n - 1) or c in (0, n - 1) else 1 for c in range(n)] for r in range(n)]


def zero_rows(m, n, k):
    """The top k rows are all 0s; the rest are 1s."""
    return [[0 if r < k else 1 for _ in range(n)] for r in range(m)]


def far_corner_zero(m, n):
    grid = [[1] * n for _ in range(m)]
    grid[m - 1][n - 1] = 0
    return grid


def random_matrix(seed, m, n, zeros):
    rng = random.Random(seed)
    grid = [[0 if rng.random() < zeros else 1 for _ in range(n)] for _ in range(m)]
    grid[rng.randrange(m)][rng.randrange(n)] = 0  # at least one 0
    return grid


SHOWN = [
    {
        "name": "Example 1",
        "args": (rows("111", "101", "111"),),
        "expect": [[2, 1, 2], [1, 0, 1], [2, 1, 2]],
    },
    {
        "name": "Example 2",
        "args": (rows("0111", "1110"),),
        "expect": [[0, 1, 2, 1], [1, 2, 1, 0]],
    },
    {"name": "Example 3", "args": (rows("10111"),), "expect": [[1, 0, 1, 2, 3]]},
]

HIDDEN = [
    {"name": "one 0", "args": ([[0]],), "expect": [[0]]},
    {"name": "all 0s", "args": (rows("0000", "0000", "0000"),)},
    {"name": "a single 1", "args": (rows("00", "01"),), "expect": [[0, 0], [0, 1]]},
    {"name": "one column", "args": (rows("1", "1", "0", "1"),), "expect": [[2], [1], [0], [1]]},
    {"name": "one 0 in the top-left corner", "args": (corner_zero(6, 7),)},
    {"name": "checkerboard", "args": (checkerboard(8),)},
    {"name": "0s round the border", "args": (zero_border(9),)},
    {"name": "random 12 x 12, a fifth 0s", "args": (random_matrix(224, 12, 12, 0.2),)},
    {"name": "random 20 x 30, few 0s", "args": (random_matrix(225, 20, 30, 0.02),)},
    {"name": "one 0 in the corner, 40 x 40", "args": (corner_zero(40, 40),)},
    {
        "name": "100 x 100, 0s in the top ten rows",
        "args": (zero_rows(100, 100, 10),),
        "limit_ms": 100,
    },
    {
        "name": "100 x 100, one 0 in the bottom-right corner",
        "args": (far_corner_zero(100, 100),),
        "limit_ms": 100,
    },
]


def brute(mat):
    """With no walls, the shortest path between two cells is their Manhattan distance, so each
    cell's answer is the smallest Manhattan distance to any 0."""
    zeros = [(r, c) for r, row in enumerate(mat) for c, v in enumerate(row) if v == 0]
    return [
        [min(abs(r - zr) + abs(c - zc) for zr, zc in zeros) for c in range(len(mat[0]))]
        for r in range(len(mat))
    ]


def naive(mat):
    """A separate breadth-first search from every 1, stopping at the first 0 it finds."""
    m, n = len(mat), len(mat[0])
    out = [[0] * n for _ in range(m)]
    for r0 in range(m):
        for c0 in range(n):
            if mat[r0][c0] == 0:
                continue
            seen = {(r0, c0)}
            queue = deque([(r0, c0, 0)])
            while queue:
                r, c, d = queue.popleft()
                if mat[r][c] == 0:
                    out[r0][c0] = d
                    break
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        queue.append((nr, nc, d + 1))
    return out


def random_cases(rng: random.Random):
    for _ in range(250):
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        zeros = rng.choice((0.05, 0.2, 0.5, 0.8))
        grid = [[0 if rng.random() < zeros else 1 for _ in range(n)] for _ in range(m)]
        grid[rng.randrange(m)][rng.randrange(n)] = 0
        yield (grid,)
