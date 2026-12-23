"""Tests for Search a 2D Matrix. Expected outputs come from solution.py, checked against brute(),
which looks at every cell.

There is no time-limited test: scanning the largest allowed grid (100 x 100) takes about a
millisecond, so no fair limit separates O(m * n) from O(log(m * n)). The large cases check
correctness on a full-size grid instead."""

import random

EXAMPLE = [[2, 4, 7, 9], [11, 15, 18, 21], [25, 28, 33, 40]]

SHOWN = [
    {"name": "Example 1", "args": (EXAMPLE, 18), "expect": True},
    {"name": "Example 2", "args": (EXAMPLE, 10), "expect": False},
    {"name": "Example 3", "args": ([[-6], [-1], [4], [9]], -1), "expect": True},
]


def chained(values: list[int], cols: int) -> list[list[int]]:
    """Cut a sorted list into rows of length cols."""
    return [values[i : i + cols] for i in range(0, len(values), cols)]


# A 100 x 100 grid of distinct values from -10,000..10,000, sorted in reading order.
BIG_VALUES = sorted(random.Random(140).sample(range(-10_000, 10_001), 10_000))
BIG = chained(BIG_VALUES, 100)
_present = set(BIG_VALUES)
# Absent values: one inside the gap after row 49 (if there is a gap), one in the middle of a row.
ROW_GAP = next(v for v in range(BIG[49][-1] + 1, BIG[50][0] + 1) if v not in _present)
IN_ROW = next(v for v in range(BIG[73][40], BIG[73][60]) if v not in _present)

HIDDEN = [
    {"name": "1 x 1, found", "args": ([[5]], 5), "expect": True},
    {"name": "1 x 1, absent", "args": ([[5]], 4), "expect": False},
    {"name": "one row, the last value", "args": ([[1, 3, 5, 7, 9]], 9), "expect": True},
    {"name": "one column, absent", "args": ([[-6], [-1], [4], [9]], 0), "expect": False},
    {"name": "the first cell", "args": (EXAMPLE, 2), "expect": True},
    {"name": "the last cell", "args": (EXAMPLE, 40), "expect": True},
    {"name": "the end of a row", "args": (EXAMPLE, 21), "expect": True},
    {"name": "the start of a row", "args": (EXAMPLE, 25), "expect": True},
    {"name": "smaller than everything", "args": (EXAMPLE, 1), "expect": False},
    {"name": "larger than everything", "args": (EXAMPLE, 41), "expect": False},
    {
        "name": "wide, with repeats in a row",
        "args": ([[1, 1, 2, 2, 2, 3], [5, 5, 5, 8, 8, 9]], 8),
        "expect": True,
    },
    {
        "name": "tall, negatives",
        "args": ([[-50, -40], [-30, -20], [-10, -5]], -25),
        "expect": False,
    },
    {"name": "100 x 100, the last cell", "args": (BIG, BIG[99][99]), "expect": True},
    {"name": "100 x 100, absent between rows", "args": (BIG, ROW_GAP), "expect": False},
    {"name": "100 x 100, absent inside a row", "args": (BIG, IN_ROW), "expect": False},
]


def brute(matrix, target):
    return any(x == target for row in matrix for x in row)


def random_cases(rng: random.Random):
    for _ in range(300):
        rows, cols = rng.randint(1, 5), rng.randint(1, 5)
        # Non-decreasing in reading order, strictly increasing from one row to the next: draw
        # sorted values with repeats, then keep only grids whose rows chain strictly.
        values = sorted(rng.choices(range(-30, 31), k=rows * cols))
        grid = chained(values, cols)
        if any(grid[r][0] <= grid[r - 1][-1] for r in range(1, rows)):
            values = sorted(rng.sample(range(-40, 41), rows * cols))
            grid = chained(values, cols)
        target = rng.choice(values) if rng.random() < 0.5 else rng.randint(-42, 42)
        yield (grid, target)
