"""Tests for Game of Life. The method changes board in place and returns nothing; the test reads
board after the call ("check": "arg0" in problem.json). Expected boards come from solution.py,
checked against brute(), which computes the next generation into a fresh board.

Every approach is O(m * n) (the in-place one only saves the copy's memory), so no test has a time
limit: the tests check correctness only."""

import random


def place(rows: int, cols: int, cells) -> list[list[int]]:
    """A dead rows x cols board with the given (r, c) cells live."""
    board = [[0] * cols for _ in range(rows)]
    for r, c in cells:
        board[r][c] = 1
    return board


def soup(seed: int, rows: int, cols: int, density: float) -> list[list[int]]:
    rng = random.Random(seed)
    return [[int(rng.random() < density) for _ in range(cols)] for _ in range(rows)]


SHOWN = [
    {
        "name": "Example 1",
        "args": ([[0, 0, 0], [1, 1, 1], [0, 0, 0]],),
        "expect": [[0, 1, 0], [0, 1, 0], [0, 1, 0]],
    },
    {
        "name": "Example 2",
        "args": ([[0, 1, 1, 0], [1, 1, 0, 1], [0, 1, 1, 1]],),
        "expect": [[1, 1, 1, 0], [1, 0, 0, 1], [1, 1, 0, 1]],
    },
    {
        "name": "Example 3",
        "args": ([[1, 1, 1], [1, 1, 1], [1, 1, 1]],),
        "expect": [[1, 0, 1], [0, 0, 0], [1, 0, 1]],
    },
]

HIDDEN = [
    {"name": "one live cell", "args": ([[1]],), "expect": [[0]]},
    {"name": "one dead cell", "args": ([[0]],), "expect": [[0]]},
    {"name": "all dead", "args": ([[0] * 4 for _ in range(3)],)},
    {"name": "one row", "args": ([[1, 1, 1, 1, 1, 0, 1]],), "expect": [[0, 1, 1, 1, 0, 0, 0]]},
    {"name": "one column", "args": ([[1], [1], [0], [1], [1], [1]],)},
    {
        "name": "a 2 x 2 block never changes",
        "args": (place(4, 4, [(1, 1), (1, 2), (2, 1), (2, 2)]),),
    },
    {"name": "all live, 2 x 2", "args": ([[1, 1], [1, 1]],), "expect": [[1, 1], [1, 1]]},
    {"name": "births in the corners", "args": ([[0, 1, 0], [1, 0, 1], [0, 0, 0]],)},
    {
        "name": "lonely and crowded cells",
        "args": ([[1, 0, 1], [0, 1, 0], [1, 1, 0], [0, 0, 1]],),
        "expect": [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 1, 0]],
    },
    {"name": "a glider", "args": (place(6, 6, [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]),)},
    {
        "name": "a glider hitting the edge",
        "args": (place(4, 4, [(1, 2), (2, 3), (3, 1), (3, 2), (3, 3)]),),
    },
    {
        "name": "a checkerboard",
        "args": ([[(r + c) % 2 for c in range(6)] for r in range(5)],),
    },
    {"name": "random 25 x 25", "args": (soup(84, 25, 25, 0.4),)},
    {"name": "25 x 25, all live", "args": ([[1] * 25 for _ in range(25)],)},
]


def brute(board):
    """Read the old board, write a new one: the straightforward version with a copy."""
    rows, cols = len(board), len(board[0])
    nxt = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            live = sum(
                board[r + dr][c + dc]
                for dr in (-1, 0, 1)
                for dc in (-1, 0, 1)
                if (dr, dc) != (0, 0) and 0 <= r + dr < rows and 0 <= c + dc < cols
            )
            nxt[r][c] = int(live == 3 or (board[r][c] == 1 and live == 2))
    return nxt


def random_cases(rng: random.Random):
    for _ in range(200):
        rows, cols = rng.randint(1, 7), rng.randint(1, 7)
        density = rng.choice((0.2, 0.4, 0.6, 0.8))
        yield ([[int(rng.random() < density) for _ in range(cols)] for _ in range(rows)],)
