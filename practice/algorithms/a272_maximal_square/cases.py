"""Tests for Maximal Square. Expected outputs come from solution.py, checked against brute(),
which checks every square from every cell, on every small case and on random ones.

The time-limited tests defeat growing a square from every cell, one row and column at a time
(naive() below, with the row check done by a built-in at C speed): on grids that are almost all
"1"s, nearly every cell grows a big square, which is O(m × n × min(m, n)²) work."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": (
            [
                ["1", "1", "0", "1", "1"],
                ["1", "1", "1", "1", "1"],
                ["0", "1", "1", "1", "1"],
                ["1", "1", "1", "1", "0"],
            ],
        ),
        "expect": 9,
    },
    {"name": "Example 2", "args": ([["0", "0"], ["0", "1"]],), "expect": 1},
    {"name": "Example 3", "args": ([["0", "0", "0"]],), "expect": 0},
]


def grid(*rows: str) -> list[list[str]]:
    return [list(row) for row in rows]


def ones_except(rows: int, cols: int, zeros: list[tuple[int, int]]) -> list[list[str]]:
    matrix = [["1"] * cols for _ in range(rows)]
    for r, c in zeros:
        matrix[r][c] = "0"
    return matrix


def random_matrix(seed: int, rows: int, cols: int, ones: float) -> list[list[str]]:
    rng = random.Random(seed)
    return [["1" if rng.random() < ones else "0" for _ in range(cols)] for _ in range(rows)]


HIDDEN = [
    {"name": "one 0", "args": ([["0"]],), "expect": 0},
    {"name": "one 1", "args": ([["1"]],), "expect": 1},
    {"name": "one row of 1s", "args": (grid("111111"),), "expect": 1},
    {"name": "one column of 1s", "args": (grid("1", "1", "1"),), "expect": 1},
    {"name": "all 1s, square", "args": (ones_except(5, 5, []),), "expect": 25},
    {"name": "all 1s, wide", "args": (ones_except(4, 7, []),), "expect": 16},
    {"name": "a missing corner", "args": (grid("011", "111", "111"),), "expect": 4},
    {"name": "a rectangle of 1s", "args": (grid("00000", "01111", "01111", "00000"),), "expect": 4},
    {"name": "checkerboard", "args": (grid("1010", "0101", "1010"),), "expect": 1},
    {
        "name": "the square is in the far corner",
        "args": (grid("1000", "0100", "0011", "0011"),),
        "expect": 4,
    },
    {"name": "random 8 x 8, mostly 1s", "args": (random_matrix(5, 8, 8, 0.85),)},
    # Nearly every cell starts a big square: growing them one by one never finishes in time.
    {
        "name": "150 x 150, 1s except two corners",
        "args": (ones_except(150, 150, [(0, 0), (149, 149)]),),
        "expect": 149 * 149,
        "limit_ms": 500,
    },
    {
        "name": "150 x 150, one 0 in the middle",
        "args": (ones_except(150, 150, [(75, 75)]),),
        "expect": 75 * 75,
        "limit_ms": 500,
    },
    {
        "name": "100 x 220, all 1s but one",
        "args": (ones_except(100, 220, [(0, 0)]),),
        "expect": 100 * 100,
        "limit_ms": 500,
    },
]


def brute(matrix):
    """Check every square, cell by cell, from every top-left corner (small grids only)."""
    rows, cols = len(matrix), len(matrix[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            for s in range(1, min(rows - r, cols - c) + 1):
                cells = (matrix[i][j] for i in range(r, r + s) for j in range(c, c + s))
                if all(v == "1" for v in cells):
                    best = max(best, s)
    return best * best


def naive(matrix):
    """From every "1", grow the square one row and column at a time while they're all "1"."""
    rows, cols = len(matrix), len(matrix[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] != "1":
                continue
            s = 1
            while r + s < rows and c + s < cols:
                if "0" in matrix[r + s][c : c + s + 1]:  # the new bottom row
                    break
                if any(matrix[i][c + s] == "0" for i in range(r, r + s)):  # the new right column
                    break
                s += 1
            best = max(best, s)
    return best * best


def random_cases(rng: random.Random):
    for _ in range(200):
        rows, cols = rng.randint(1, 6), rng.randint(1, 6)
        ones = rng.choice([0.3, 0.7, 0.9, 1.0])
        yield ([["1" if rng.random() < ones else "0" for _ in range(cols)] for _ in range(rows)],)
