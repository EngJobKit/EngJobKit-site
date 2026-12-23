"""Tests for Rotting Oranges. Expected outputs come from solution.py, checked against brute()
(simulate the rot minute by minute, scanning the whole grid each minute) on every small case and
on random ones.

The time-limited tests defeat that simulation (naive() below is a faster way to write it): a
line of about 800 oranges winding through a 100 x 100 crate takes about 800 minutes to rot, and
each minute's scan looks at all 10,000 cells, millions of cell checks against one search of 800
oranges. They also defeat a search from each fresh orange to its nearest rotten one (about
800 * 800 / 2 steps). The lines are about 800 oranges long, so a recursive search from the
rotten end stays under 1,000 calls deep, which fits the browser's Java and C++ call stacks."""

import random


def rows(*lines):
    """["21", "01"] -> [[2, 1], [0, 1]]: grids are easier to read as text."""
    return [[int(ch) for ch in line] for line in lines]


def snake(n):
    """A line of fresh oranges winding through the grid, with a rotten one at its start."""
    grid = [[0] * n for _ in range(n)]
    for r in range(0, n, 2):
        grid[r] = [1] * n
        if r + 1 < n:
            grid[r + 1][n - 1 if r % 4 == 0 else 0] = 1
    grid[0][0] = 2
    return grid


def winding_line(n, turns):
    """A line of fresh oranges winding back and forth across the top of an empty n x n crate,
    `turns` rows long, with a rotten orange at its start."""
    grid = [[0] * n for _ in range(n)]
    for i in range(turns):
        grid[2 * i] = [1] * n
        if i + 1 < turns:
            grid[2 * i + 1][n - 1 if i % 2 == 0 else 0] = 1
    grid[0][0] = 2
    return grid


def spiral(n, length):
    """A line of `length` fresh oranges spiralling inwards from the top-left corner, with an
    empty cell between its turns. Its outer end is rotten, and a lone fresh orange sits in the
    middle of the crate, where the rot never reaches it."""
    grid = [[0] * n for _ in range(n)]
    r, c, dr, dc = 0, 0, 0, 1
    grid[r][c] = 1
    for _ in range(length - 1):
        for _turn in range(2):
            r1, c1, r2, c2 = r + dr, c + dc, r + 2 * dr, c + 2 * dc
            blocked = (0 <= r2 < n and 0 <= c2 < n) and grid[r2][c2] == 1
            if 0 <= r1 < n and 0 <= c1 < n and not blocked:
                break
            dr, dc = dc, -dr  # turn clockwise
        r, c = r + dr, c + dc
        grid[r][c] = 1
    grid[0][0] = 2
    grid[n // 2][n // 2] = 1
    return grid


def random_crate(seed, m, n, empty, rotten):
    rng = random.Random(seed)
    grid = [[0 if rng.random() < empty else 1 for _ in range(n)] for _ in range(m)]
    cells = [(r, c) for r in range(m) for c in range(n)]
    for r, c in rng.sample(cells, rotten):
        grid[r][c] = 2
    return grid


SHOWN = [
    {"name": "Example 1", "args": (rows("1102", "0111", "1100"),), "expect": 5},
    {"name": "Example 2", "args": (rows("21112"),), "expect": 2},
    {"name": "Example 3", "args": (rows("201", "101"),), "expect": -1},
]

HIDDEN = [
    {"name": "one empty cell", "args": ([[0]],), "expect": 0},
    {"name": "one fresh orange", "args": ([[1]],), "expect": -1},
    {"name": "one rotten orange", "args": ([[2]],), "expect": 0},
    {"name": "no oranges at all", "args": (rows("000", "000"),), "expect": 0},
    {"name": "fresh oranges, none rotten", "args": (rows("11", "10"),), "expect": -1},
    {"name": "every orange already rotten", "args": (rows("22", "02"),), "expect": 0},
    {"name": "one column", "args": (rows("1", "1", "2", "1"),), "expect": 2},
    {"name": "touching only at a corner", "args": (rows("210", "001"),), "expect": -1},
    {
        "name": "a full crate, rotten in one corner",
        "args": ([[2] + [1] * 5] + [[1] * 6 for _ in range(5)],),
    },
    {"name": "a long winding line", "args": (snake(15),), "expect": 126},
    {"name": "random 10 x 10, three rotten", "args": (random_crate(221, 10, 10, 0.2, 3),)},
    {"name": "random 12 x 12, one rotten", "args": (random_crate(222, 12, 12, 0.1, 1),)},
    {
        "name": "807 oranges in a winding line, 100 x 100",
        "args": (winding_line(100, 8),),
        "expect": 806,
        "limit_ms": 40,
    },
    {
        "name": "a spiral of 800 oranges and a lone one, 100 x 100",
        "args": (spiral(100, 800),),
        "expect": -1,
        "limit_ms": 40,
    },
]


def brute(grid):
    """Simulate: each minute, scan the whole grid for fresh oranges next to a rotten one and rot
    them all at once. Stop when a minute changes nothing."""
    grid = [row[:] for row in grid]
    m, n = len(grid), len(grid[0])
    minutes = 0
    while True:
        to_rot = [
            (r, c)
            for r in range(m)
            for c in range(n)
            if grid[r][c] == 1
            and any(
                0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 2
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))
            )
        ]
        if not to_rot:
            break
        for r, c in to_rot:  # after the scan, so this minute's rot doesn't spread yet
            grid[r][c] = 2
        minutes += 1
    if any(1 in row for row in grid):
        return -1
    return minutes


def naive(grid):
    """The same simulation written for speed: each minute, copy the grid and let every rotten
    orange rot its fresh neighbours in the copy. Still a scan of the whole grid per minute."""
    grid = [row[:] for row in grid]
    m, n = len(grid), len(grid[0])
    minutes = 0
    while True:
        new = [row[:] for row in grid]
        changed = False
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                        if 0 <= nr < m and 0 <= nc < n and new[nr][nc] == 1:
                            new[nr][nc] = 2
                            changed = True
        if not changed:
            break
        grid = new
        minutes += 1
    return -1 if any(1 in row for row in grid) else minutes


def random_cases(rng: random.Random):
    for _ in range(300):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        weights = rng.choice(((1, 3, 1), (2, 3, 1), (1, 5, 1), (3, 2, 1), (1, 1, 0)))
        yield ([[rng.choices((0, 1, 2), weights)[0] for _ in range(n)] for _ in range(m)],)
