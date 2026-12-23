"""Tests for Walls and Gates. The method fills `rooms` in place and returns nothing, so the tests
compare `rooms` after the call ("check": "arg0" in problem.json). Expected outputs come from
solution.py, checked against brute() (relax every room from its neighbours until nothing
changes) on every small case and on random ones.

The time-limited tests defeat a separate breadth-first search from each gate (naive() below):
with 250 or 296 gates on a 75 x 75 floor it is that many searches of up to 5,625 rooms, against
one search from all the gates at once. The gates on every border cell also defeat a search from
each room to its nearest gate (each one explores a diamond of a few hundred rooms) and a search
from each gate that only continues into rooms it improves (the gates of each edge, taken in
order, each improve a large part of the floor). Empty rooms are 2147483647 (INF), 12 bytes of
JSON each, so the grids stay at 75 x 75 to keep each input under 100 KB."""

import random
from collections import deque

INF = 2147483647


def parse(*lines):
    """Grids as text: '.' an empty room, '#' a wall, 'G' a gate."""
    code = {".": INF, "#": -1, "G": 0}
    return [[code[ch] for ch in line] for line in lines]


def corridor(n):
    """A one-cell-wide corridor that winds through an n x n block of walls, with a gate at its
    start."""
    grid = [[-1] * n for _ in range(n)]
    for r in range(0, n, 2):
        grid[r] = [INF] * n
        if r + 1 < n:
            grid[r + 1][n - 1 if r % 4 == 0 else 0] = INF
    grid[0][0] = 0
    return grid


def random_floor(seed, m, n, walls, gates):
    rng = random.Random(seed)
    grid = [[-1 if rng.random() < walls else INF for _ in range(n)] for _ in range(m)]
    cells = [(r, c) for r in range(m) for c in range(n)]
    for r, c in rng.sample(cells, gates):
        grid[r][c] = 0
    return grid


def gates_around(seed, n, walls):
    """A gate on every border cell, and walls scattered over the inside."""
    rng = random.Random(seed)
    grid = [[-1 if rng.random() < walls else INF for _ in range(n)] for _ in range(n)]
    for i in range(n):
        grid[0][i] = grid[n - 1][i] = grid[i][0] = grid[i][n - 1] = 0
    return grid


SHOWN = [
    {
        "name": "Example 1",
        "args": (parse("G..#", ".#..", "...G"),),
        "expect": [[0, 1, 2, -1], [1, -1, 2, 1], [2, 2, 1, 0]],
    },
    {
        "name": "Example 2",
        "args": (parse(".#G", "#.."),),
        "expect": [[INF, -1, 0], [-1, 2, 1]],
    },
    {
        "name": "Example 3",
        "args": (parse(".#", ".."),),
        "expect": [[INF, -1], [INF, INF]],
    },
]

HIDDEN = [
    {"name": "one gate", "args": ([[0]],), "expect": [[0]]},
    {"name": "one wall", "args": ([[-1]],), "expect": [[-1]]},
    {"name": "one empty room, no gate", "args": ([[INF]],), "expect": [[INF]]},
    {
        "name": "one row, a wall shuts off the far room",
        "args": (parse("..G.#."),),
        "expect": [[2, 1, 0, 1, -1, INF]],
    },
    {"name": "one column", "args": (parse(".", ".", "G", ".", "."),)},
    {"name": "every cell a gate", "args": (parse("GGG", "GGG"),)},
    {
        "name": "gates at both ends of a corridor",
        "args": (parse("G.......G"),),
        "expect": [[0, 1, 2, 3, 4, 3, 2, 1, 0]],
    },
    {
        "name": "a room walled in among open rooms",
        "args": (parse("G....", ".###.", ".#.#.", ".###."),),
    },
    {"name": "a long winding corridor", "args": (corridor(15),)},
    {"name": "random 10 x 12, a quarter walls", "args": (random_floor(220, 10, 12, 0.25, 3),)},
    {"name": "random 20 x 20, few gates", "args": (random_floor(221, 20, 20, 0.2, 2),)},
    {
        "name": "75 x 75, 250 gates scattered among walls",
        "args": (random_floor(222, 75, 75, 0.2, 250),),
        "limit_ms": 80,
    },
    {
        "name": "75 x 75, a gate on every border cell",
        "args": (gates_around(223, 75, 0.0),),
        "limit_ms": 80,
    },
]


def brute(rooms):
    """Give every room the best distance its neighbours offer, plus one, and repeat until nothing
    changes. Slow, but plainly the shortest distance."""
    grid = [row[:] for row in rooms]
    m, n = len(grid), len(grid[0])
    changed = True
    while changed:
        changed = False
        for r in range(m):
            for c in range(n):
                if grid[r][c] <= 0:
                    continue  # walls and gates never change
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if (
                        0 <= nr < m
                        and 0 <= nc < n
                        and 0 <= grid[nr][nc] < INF  # a gate, or a room with a distance
                        and grid[nr][nc] + 1 < grid[r][c]
                    ):
                        grid[r][c] = grid[nr][nc] + 1
                        changed = True
    return grid


def naive(rooms):
    """A separate breadth-first search from each gate, keeping the smallest distance seen for
    each room. Correct, but one full search per gate."""
    m, n = len(rooms), len(rooms[0])
    gates = [(r, c) for r in range(m) for c in range(n) if rooms[r][c] == 0]
    for gr, gc in gates:
        dist = {(gr, gc): 0}
        queue = deque([(gr, gc)])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and rooms[nr][nc] > 0 and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    rooms[nr][nc] = min(rooms[nr][nc], dist[(nr, nc)])
                    queue.append((nr, nc))
    return rooms


def random_cases(rng: random.Random):
    for _ in range(250):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        walls = rng.choice((0.0, 0.2, 0.4))
        grid = [[-1 if rng.random() < walls else INF for _ in range(n)] for _ in range(m)]
        for _ in range(rng.randint(0, 3)):
            grid[rng.randrange(m)][rng.randrange(n)] = 0
        yield (grid,)
