"""Tests for Number of Islands. Expected outputs come from solution.py, checked against brute()
(union-find over every pair of neighbouring land cells) on every case and on random ones.

There is no time-limited test: every sensible approach (one search per island, union-find) is
O(m * n), and the per-cell search that brute force suggests is not something a solver writes to
count islands. Large islands are tree-shaped (combs), so a solver's recursive search stays a few
hundred calls deep, which fits the browser's Java and C++ call stacks; snakes and solid blocks,
where the recursion is as deep as the island is big, stay under 1,000 cells."""

import random


def rows(*lines):
    """["110", "011"] -> [["1", "1", "0"], ["0", "1", "1"]]: grids are easier to read as text."""
    return [list(line) for line in lines]


def filled(m, n, ch):
    return [[ch] * n for _ in range(m)]


def checkerboard(n):
    return [["1" if (r + c) % 2 == 0 else "0" for c in range(n)] for r in range(n)]


def snake(n):
    """One island that winds through the grid: full rows of land, joined at alternate ends."""
    grid = filled(n, n, "0")
    for r in range(0, n, 2):
        grid[r] = ["1"] * n
        if r + 1 < n:
            grid[r + 1][n - 1 if r % 4 == 0 else 0] = "1"
    return grid


def rings(n):
    """Concentric squares, alternately land and water: islands inside lakes inside islands."""
    return [
        ["1" if min(r, c, n - 1 - r, n - 1 - c) % 2 == 0 else "0" for c in range(n)]
        for r in range(n)
    ]


def combs(n):
    """Two interlocking combs: one hangs from the top row, the other stands on the bottom row,
    and their teeth alternate with a column of water between them. Two big tree-shaped
    islands."""
    grid = filled(n, n, "0")
    grid[0] = ["1"] * n
    grid[n - 1] = ["1"] * n
    for c in range(0, n, 4):
        for r in range(1, n - 2):
            grid[r][c] = "1"  # a tooth of the top comb, stopping short of the bottom row
    for c in range(2, n, 4):
        for r in range(2, n - 1):
            grid[r][c] = "1"  # a tooth of the bottom comb, stopping short of the top row
    return grid


def random_grid(seed, m, n, land):
    rng = random.Random(seed)
    return [["1" if rng.random() < land else "0" for _ in range(n)] for _ in range(m)]


SHOWN = [
    {
        "name": "Example 1",
        "args": (rows("11001", "10011", "00100", "10001"),),
        "expect": 5,
    },
    {"name": "Example 2", "args": (rows("111", "101", "111"),), "expect": 1},
    {"name": "Example 3", "args": (rows("101", "010", "101"),), "expect": 5},
]

HIDDEN = [
    {"name": "one water cell", "args": ([["0"]],), "expect": 0},
    {"name": "one land cell", "args": ([["1"]],), "expect": 1},
    {"name": "all water", "args": (filled(4, 5, "0"),), "expect": 0},
    {"name": "one row", "args": (rows("1011001"),), "expect": 3},
    {"name": "one column", "args": (rows("1", "1", "0", "1"),), "expect": 2},
    {"name": "a diagonal line touches only at corners", "args": (rows("100", "010", "001"),)},
    {"name": "stripes", "args": (rows("10101", "10101", "10101"),), "expect": 3},
    {"name": "all land, 30 x 30", "args": (filled(30, 30, "1"),), "expect": 1},
    {"name": "checkerboard, 30 x 30", "args": (checkerboard(30),), "expect": 450},
    {"name": "one winding island", "args": (snake(25),), "expect": 1},
    {"name": "islands inside lakes inside islands", "args": (rings(9),), "expect": 3},
    {"name": "random 12 x 15, half land", "args": (random_grid(218, 12, 15, 0.5),)},
    {"name": "two interlocking combs, 100 x 100", "args": (combs(100),), "expect": 2},
    {"name": "random 100 x 100, a third land", "args": (random_grid(219, 100, 100, 0.33),)},
]


def brute(grid):
    """Union-find: join every pair of neighbouring land cells, then count the groups."""
    m, n = len(grid), len(grid[0])
    parent = {(r, c): (r, c) for r in range(m) for c in range(n) if grid[r][c] == "1"}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for r, c in parent:
        for nr, nc in ((r + 1, c), (r, c + 1)):
            if (nr, nc) in parent:
                parent[find((r, c))] = find((nr, nc))
    return sum(1 for cell in parent if find(cell) == cell)


def random_cases(rng: random.Random):
    for _ in range(250):
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        land = rng.choice((0.2, 0.4, 0.6, 0.8))
        yield ([["1" if rng.random() < land else "0" for _ in range(n)] for _ in range(m)],)
