"""Tests for Max Area of Island. Expected outputs come from solution.py, checked against brute()
(union-find with group sizes) on every small case and on random ones.

The time-limited tests defeat the search-from-every-land-cell approach (naive() below): it
measures an island of k cells k times, k^2 steps, so a 1,275-cell island costs it over 1.6
million steps against about 1,300 for one search per island. The large islands are tree-shaped
(a comb and a fishbone), so a solver's recursive search stays about a hundred calls deep, which fits
the browser's Java and C++ call stacks; solid blocks and snakes, where the recursion is as deep as
the island is big, stay under 1,000 cells."""

import random


def rows(*lines):
    """["110", "011"] -> [[1, 1, 0], [0, 1, 1]]: grids are easier to read as text."""
    return [[int(ch) for ch in line] for line in lines]


def filled(m, n, value):
    return [[value] * n for _ in range(m)]


def checkerboard(n):
    return [[1 if (r + c) % 2 == 0 else 0 for c in range(n)] for r in range(n)]


def snake(n):
    """One island that winds through the grid: full rows of land, joined at alternate ends."""
    grid = filled(n, n, 0)
    for r in range(0, n, 2):
        grid[r] = [1] * n
        if r + 1 < n:
            grid[r + 1][n - 1 if r % 4 == 0 else 0] = 1
    return grid


def ring(n):
    return [[1 if r in (0, n - 1) or c in (0, n - 1) else 0 for c in range(n)] for r in range(n)]


def comb(n):
    """A comb filling an n x n grid: the top row, with a tooth down every other column."""
    grid = filled(n, n, 0)
    grid[0] = [1] * n
    for c in range(0, n, 2):
        for r in range(1, n):
            grid[r][c] = 1
    return grid


def fishbone(n):
    """A fishbone, a spine down one column with a rib across every other row, beside a separate
    straight island down the left edge."""
    grid = filled(n, n, 0)
    spine = 3 * n // 5
    for r in range(n):
        grid[r][0] = 1  # the straight island; column 1 stays water
        grid[r][spine] = 1
        if r % 2 == 0:
            for c in range(2, n):
                grid[r][c] = 1
    return grid


def with_block(seed, m, n, top, left, size):
    """Scattered single cells and pairs, plus one solid size x size block at (top, left)."""
    rng = random.Random(seed)
    grid = [[1 if rng.random() < 0.15 else 0 for _ in range(n)] for _ in range(m)]
    for r in range(max(0, top - 1), min(m, top + size + 1)):
        for c in range(max(0, left - 1), min(n, left + size + 1)):
            grid[r][c] = 0  # a moat, so the scattered land doesn't join the block
    for r in range(top, top + size):
        for c in range(left, left + size):
            grid[r][c] = 1
    return grid


def random_grid(seed, m, n, land):
    rng = random.Random(seed)
    return [[1 if rng.random() < land else 0 for _ in range(n)] for _ in range(m)]


SHOWN = [
    {
        "name": "Example 1",
        "args": (rows("11000", "10011", "00110", "01010"),),
        "expect": 5,
    },
    {"name": "Example 2", "args": (rows("000", "000"),), "expect": 0},
    {"name": "Example 3", "args": (rows("101", "010", "101"),), "expect": 1},
]

HIDDEN = [
    {"name": "one land cell", "args": ([[1]],), "expect": 1},
    {"name": "one water cell", "args": ([[0]],), "expect": 0},
    {"name": "one row", "args": (rows("11011101"),), "expect": 3},
    {"name": "one column", "args": (rows("1", "0", "1", "1"),), "expect": 2},
    {"name": "two islands of the same size", "args": (rows("1100", "0000", "0011"),)},
    {"name": "a ring around a lake", "args": (ring(6),), "expect": 20},
    {"name": "a cross touching all four edges", "args": (rows("00100", "00100", "11111"),)},
    {"name": "checkerboard, 20 x 20", "args": (checkerboard(20),), "expect": 1},
    {"name": "all land, 30 x 30", "args": (filled(30, 30, 1),), "expect": 900},
    {"name": "one winding island", "args": (snake(25),), "expect": 337},
    {
        "name": "the biggest island in the bottom-right corner",
        "args": (with_block(219, 20, 20, 15, 15, 5),),
        "expect": 25,
    },
    {"name": "random 15 x 15, half land", "args": (random_grid(220, 15, 15, 0.5),)},
    {"name": "a comb filling 50 x 50", "args": (comb(50),), "expect": 1275, "limit_ms": 200},
    {"name": "a fishbone and a line, 50 x 50", "args": (fishbone(50),), "limit_ms": 200},
]


def brute(grid):
    """Union-find: join every pair of neighbouring land cells, then the biggest group's size."""
    m, n = len(grid), len(grid[0])
    parent = {(r, c): (r, c) for r in range(m) for c in range(n) if grid[r][c] == 1}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for r, c in parent:
        for nr, nc in ((r + 1, c), (r, c + 1)):
            if (nr, nc) in parent:
                parent[find((r, c))] = find((nr, nc))
    sizes = {}
    for cell in parent:
        root = find(cell)
        sizes[root] = sizes.get(root, 0) + 1
    return max(sizes.values(), default=0)


def naive(grid):
    """From every land cell, search its whole island to measure it, and keep the largest. Correct,
    but each island is measured once per cell in it."""
    m, n = len(grid), len(grid[0])
    best = 0
    for r0 in range(m):
        for c0 in range(n):
            if grid[r0][c0] != 1:
                continue
            seen = {(r0, c0)}
            stack = [(r0, c0)]
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            best = max(best, len(seen))
    return best


def random_cases(rng: random.Random):
    for _ in range(250):
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        land = rng.choice((0.2, 0.4, 0.6, 0.8))
        yield ([[1 if rng.random() < land else 0 for _ in range(n)] for _ in range(m)],)
