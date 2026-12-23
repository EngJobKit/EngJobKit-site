"""Tests for Nearest Exit from Entrance in Maze. Expected outputs come from solution.py, checked
against brute() (give the entrance distance 0 and relax every cell's distance until nothing
changes, then take the nearest exit) on every small case and on random ones.

The time-limited tests defeat a depth-first search that goes back into a cell whenever it finds
a shorter way there (naive() below): it is correct, but on large open areas it keeps finding
slightly shorter routes and redoing every cell beyond them, while breadth-first search stops at
the first exit after a few thousand cells."""

import random


def rows(*lines):
    """["+.+", "..."] -> [["+", ".", "+"], [".", ".", "."]]: mazes are easier to read as text."""
    return [list(line) for line in lines]


def walled(m, n):
    """All walls."""
    return [["+"] * n for _ in range(m)]


def open_floor(m, n):
    return [["."] * n for _ in range(m)]


def corridor(n):
    """A one-cell-wide corridor winding through an n x n block of walls, from (1, 1) to an exit
    on the bottom edge."""
    maze = walled(n, n)
    path_rows = list(range(1, n - 1, 2))
    for i, r in enumerate(path_rows):
        for c in range(1, n - 1):
            maze[r][c] = "."
        if i + 1 < len(path_rows):
            maze[r + 1][n - 2 if i % 2 == 0 else 1] = "."
    last = path_rows[-1]
    exit_col = n - 2 if len(path_rows) % 2 == 1 else 1
    for r in range(last + 1, n):
        maze[r][exit_col] = "."
    return maze


def random_maze(seed, m, n, walls, entrance):
    rng = random.Random(seed)
    maze = [["+" if rng.random() < walls else "." for _ in range(n)] for _ in range(m)]
    maze[entrance[0]][entrance[1]] = "."
    return maze


SHOWN = [
    {
        "name": "Example 1",
        "args": (rows("+.+++", "+...+", "+++.+", "+....", "+++++"), [2, 3]),
        "expect": 2,
    },
    {
        "name": "Example 2",
        "args": (rows("++++", "...+", "++.+", "++.+"), [1, 0]),
        "expect": 4,
    },
    {
        "name": "Example 3",
        "args": (rows("++++", "+..+", "++++"), [1, 2]),
        "expect": -1,
    },
]

HIDDEN = [
    {"name": "one cell: the entrance itself", "args": ([["."]], [0, 0]), "expect": -1},
    {"name": "one row", "args": (rows("+...+"), [0, 2]), "expect": 1},
    {"name": "one row, a wall in the way", "args": (rows(".+."), [0, 0]), "expect": -1},
    {"name": "one column", "args": (rows(".", ".", "+"), [1, 0]), "expect": 1},
    {"name": "2 x 2, entrance in a corner", "args": (open_floor(2, 2), [0, 0]), "expect": 1},
    {"name": "walled in on all sides", "args": (rows("+++", "+.+", "+++"), [1, 1]), "expect": -1},
    {
        "name": "on the edge, the only way out is the long way round",
        "args": (rows("+++++", "....+", "+++.+", "+...+", "+.+++"), [1, 0]),
        "expect": 8,
    },
    {
        "name": "two exits at different distances",
        "args": (rows("+.+++++", "+.....+", "+.+++.+", "......+", "+++++++"), [3, 5]),
        "expect": 5,
    },
    {"name": "a long winding corridor", "args": (corridor(15), [1, 1])},
    {"name": "open floor, entrance off-centre", "args": (open_floor(9, 12), [3, 8])},
    {
        "name": "random 15 x 15, a third walls",
        "args": (random_maze(225, 15, 15, 0.33, [7, 7]), [7, 7]),
    },
    {
        "name": "random 20 x 20, a quarter walls",
        "args": (random_maze(226, 20, 20, 0.25, [9, 12]), [9, 12]),
    },
    {
        "name": "100 x 100, open floor, entrance in the middle",
        "args": (open_floor(100, 100), [50, 50]),
        "expect": 49,
        "limit_ms": 200,
    },
    {
        "name": "100 x 100, a quarter walls",
        "args": (random_maze(227, 100, 100, 0.25, [50, 49]), [50, 49]),
        "limit_ms": 200,
    },
]


STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def brute(maze, entrance):
    """Give the entrance distance 0, then keep relaxing every empty cell from its neighbours (a
    neighbour is at most one further) until nothing changes. The answer is the smallest distance
    of an empty border cell other than the entrance."""
    m, n = len(maze), len(maze[0])
    inf = float("inf")
    dist = [[inf] * n for _ in range(m)]
    dist[entrance[0]][entrance[1]] = 0
    changed = True
    while changed:
        changed = False
        for r in range(m):
            for c in range(n):
                if maze[r][c] == "+" or dist[r][c] == inf:
                    continue
                for dr, dc in STEPS:
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < m
                        and 0 <= nc < n
                        and maze[nr][nc] == "."
                        and dist[r][c] + 1 < dist[nr][nc]
                    ):
                        dist[nr][nc] = dist[r][c] + 1
                        changed = True
    exits = [
        dist[r][c]
        for r in range(m)
        for c in range(n)
        if (r in (0, m - 1) or c in (0, n - 1)) and [r, c] != list(entrance)
    ]
    best = min(exits, default=inf)
    return -1 if best == inf else best


def naive(maze, entrance):
    """Depth-first search that keeps the best distance found for each cell and goes back into a
    cell whenever a shorter way to it turns up. Correct, but far too slow on open floors."""
    m, n = len(maze), len(maze[0])
    start = (entrance[0], entrance[1])
    best = {start: 0}
    stack = [start]
    while stack:
        r, c = stack.pop()
        d = best[(r, c)]
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < m
                and 0 <= nc < n
                and maze[nr][nc] == "."
                and d + 1 < best.get((nr, nc), m * n + 1)
            ):
                best[(nr, nc)] = d + 1
                stack.append((nr, nc))
    exits = [
        d for (r, c), d in best.items() if (r in (0, m - 1) or c in (0, n - 1)) and (r, c) != start
    ]
    return min(exits, default=-1)


def random_cases(rng: random.Random):
    for _ in range(300):
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        walls = rng.choice((0.0, 0.2, 0.35, 0.5))
        maze = [["+" if rng.random() < walls else "." for _ in range(n)] for _ in range(m)]
        er, ec = rng.randrange(m), rng.randrange(n)
        maze[er][ec] = "."
        yield (maze, [er, ec])
