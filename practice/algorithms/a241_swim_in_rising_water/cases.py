"""Tests for Swim in Rising Water. Expected outputs come from solution.py, checked against brute()
(raise the water one step at a time and search at each level) on every case and on random ones.

The time-limited tests are 100 x 100 valleys where brute(), O(n^4), takes many seconds: the half
around the start floods early, a wall of the highest squares keeps the corner out of reach, and
each of the thousands of searches before the wall floods walks the whole flooded half again.
Dijkstra takes a few milliseconds and binary search on the time with a BFS about 50 ms; both
pass. (LeetCode stops at 50 x 50, where even the O(n^4) scan finishes in well under a second.)"""

import random


def fill(n, order, values):
    """An n x n grid with values[i] at the square order[i]."""
    grid = [[0] * n for _ in range(n)]
    for (r, c), v in zip(order, values, strict=True):
        grid[r][c] = v
    return grid


def random_valley(n, seed):
    """A random arrangement of 0..n²-1 with 0 at the start and 1 at the corner."""
    rng = random.Random(seed)
    middle = [(r, c) for r in range(n) for c in range(n) if (r, c) not in ((0, 0), (n - 1, n - 1))]
    values = list(range(2, n * n))
    rng.shuffle(values)
    return fill(n, [(0, 0), (n - 1, n - 1), *middle], [0, 1, *values])


def walled(n, wall_row, seed, gap=None):
    """Row `wall_row` holds the highest values (in random order, or with its lowest value at
    column `gap`). Above it: 0 at the start and the lowest values. Below it: 1 at the corner and
    the values in between. Everything above the wall floods before anything below it."""
    rng = random.Random(seed)
    above = [(r, c) for r in range(wall_row) for c in range(n) if (r, c) != (0, 0)]
    below = [(r, c) for r in range(wall_row + 1, n) for c in range(n) if (r, c) != (n - 1, n - 1)]
    wall = [(wall_row, c) for c in range(n)]
    low = list(range(2, 2 + len(above)))
    mid = list(range(2 + len(above), 2 + len(above) + len(below)))
    top = list(range(n * n - n, n * n))
    for vals in (low, mid, top):
        rng.shuffle(vals)
    if gap is not None:
        top.remove(n * n - n)
        top.insert(gap, n * n - n)
    return fill(n, [(0, 0), (n - 1, n - 1), *above, *below, *wall], [0, 1, *low, *mid, *top])


def snake(n):
    """Values increase along a snake through the rows: left to right, then right to left, and so
    on. With n odd the corner is the highest square; with n even the best route goes down the
    right edge."""
    grid = [[0] * n for _ in range(n)]
    v = 0
    for r in range(n):
        cols = range(n) if r % 2 == 0 else range(n - 1, -1, -1)
        for c in cols:
            grid[r][c] = v
            v += 1
    return grid


SHOWN = [
    {"name": "Example 1", "args": ([[0, 3], [2, 1]],), "expect": 2},
    {"name": "Example 2", "args": ([[0, 7, 6], [1, 8, 5], [2, 3, 4]],), "expect": 4},
    {
        "name": "Example 3",
        "args": ([[0, 1, 2, 3], [14, 15, 9, 13], [5, 6, 7, 8], [10, 11, 12, 4]],),
        "expect": 9,
    },
]

HIDDEN = [
    {"name": "a single square", "args": ([[0]],), "expect": 0},
    {"name": "the corner is the highest square", "args": ([[0, 1], [2, 3]],), "expect": 3},
    {"name": "wait for the start to flood", "args": ([[3, 0], [1, 2]],), "expect": 3},
    {
        "name": "a long detour through low squares",
        "args": ([[0, 8, 7], [1, 6, 5], [2, 3, 4]],),
        "expect": 4,
    },
    {"name": "a snake of rising squares, 5 x 5", "args": (snake(5),), "expect": 24},
    {"name": "a snake of rising squares, 6 x 6", "args": (snake(6),)},
    {"name": "a wall with its gap at the left edge", "args": (walled(6, 3, 1, gap=0),)},
    {"name": "a wall with its gap at the right edge", "args": (walled(7, 2, 2, gap=6),)},
    {"name": "random 10 x 10", "args": (random_valley(10, 3),)},
    {"name": "random 30 x 30", "args": (random_valley(30, 4),)},
    {"name": "a wall across the middle, 40 x 40", "args": (walled(40, 20, 5),)},
    {
        "name": "100 x 100, a wall across the middle",
        "args": (walled(100, 50, 6),),
        "expect": 9900,
        "limit_ms": 500,
    },
    {
        "name": "100 x 100, a wall near the bottom",
        "args": (walled(100, 70, 7),),
        "expect": 9900,
        "limit_ms": 500,
    },
]


def brute(grid):
    """Let the water rise one step at a time, from the higher of the two ends, and search the
    flooded squares from the start at each level: the first level that reaches the corner."""
    n = len(grid)
    t = max(grid[0][0], grid[n - 1][n - 1])
    while True:
        seen, stack = {(0, 0)}, [(0, 0)]
        while stack:
            r, c = stack.pop()
            if (r, c) == (n - 1, n - 1):
                return t
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] <= t:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        t += 1


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(1, 6)
        values = list(range(n * n))
        rng.shuffle(values)
        yield ([values[r * n : (r + 1) * n] for r in range(n)],)
