"""Tests for Longest Increasing Path in a Matrix. Expected outputs come from solution.py, checked
against brute().

brute() is the search from every cell without a memo. It is exponential when paths branch and
meet again, as on a slope (each cell has two larger neighbours), so the time-limited tests use
slopes and a snake. The longest path in any test is at most 900 cells, so a memoized depth-first
search recurses at most 900 calls deep, which the browser's Java and C++ can handle."""

import random

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))

SHOWN = [
    {"name": "Example 1", "args": ([[5, 4, 1], [6, 2, 3], [7, 8, 0]],), "expect": 6},
    {"name": "Example 2", "args": ([[1, 2], [4, 3]],), "expect": 4},
    {"name": "Example 3", "args": ([[4, 4], [4, 4]],), "expect": 1},
]


def slope(n: int):
    """value = row + column: every cell has two larger neighbours (below and to the right)."""
    return [[r + c for c in range(n)] for r in range(n)]


def noisy_slope(seed: int, n: int):
    """A slope with a little noise, so the uphill steps are less regular."""
    rng = random.Random(seed)
    return [[3 * (r + c) + rng.randint(0, 2) for c in range(n)] for r in range(n)]


def snake(n: int):
    """1 to n*n along rows that alternate direction: the longest path visits every cell."""
    return [[r * n + (c if r % 2 == 0 else n - 1 - c) + 1 for c in range(n)] for r in range(n)]


def digits(seed: int, rows: int, cols: int):
    rng = random.Random(seed)
    return [[rng.randint(0, 9) for _ in range(cols)] for _ in range(rows)]


HIDDEN = [
    {"name": "one cell", "args": ([[7]],), "expect": 1},
    {"name": "one row, increasing", "args": ([[1, 2, 3, 4, 5, 6]],), "expect": 6},
    {"name": "one column, decreasing", "args": ([[9], [7], [5], [3]],), "expect": 4},
    {"name": "all zeros", "args": ([[0, 0], [0, 0]],), "expect": 1},
    {"name": "equal neighbours don't count", "args": ([[1, 2, 2, 3]],), "expect": 2},
    {"name": "a spiral", "args": ([[1, 2, 3], [8, 9, 4], [7, 6, 5]],), "expect": 9},
    {
        "name": "the best path starts in the middle",
        "args": ([[9, 8, 7], [2, 1, 6], [3, 4, 5]],),
        "expect": 9,
    },
    {
        "name": "the largest values",
        "args": ([[2147483647, 0], [2147483646, 1]],),
        "expect": 4,
    },
    {"name": "5 x 6 random digits", "args": (digits(5, 5, 6),)},
    {"name": "200 x 200 random digits", "args": (digits(263, 200, 200),)},
    # Paths branch and meet everywhere: the search without a memo never finishes.
    {"name": "100 x 100 slope", "args": (slope(100),), "expect": 199, "limit_ms": 500},
    {"name": "100 x 100 slope with noise", "args": (noisy_slope(29, 100),), "limit_ms": 500},
    {"name": "30 x 30 snake", "args": (snake(30),), "expect": 900, "limit_ms": 500},
]


def brute(matrix):
    """Search every increasing path from every cell, with no memo (small inputs only)."""
    rows, cols = len(matrix), len(matrix[0])

    def walk(r, c):
        best = 1
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + walk(nr, nc))
        return best

    return max(walk(r, c) for r in range(rows) for c in range(cols))


def random_cases(rng: random.Random):
    for _ in range(200):
        rows, cols = rng.randint(1, 5), rng.randint(1, 5)
        high = rng.choice((2, 5, 20))
        yield ([[rng.randint(0, high) for _ in range(cols)] for _ in range(rows)],)
