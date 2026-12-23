"""Tests for Surrounded Regions. The method changes `board` in place and returns nothing, so the
tests compare `board` after the call ("check": "arg0" in problem.json). Expected outputs come
from solution.py, checked against brute() (search from every "O" to see whether it reaches the
border) on every small case and on random ones.

The time-limited tests defeat that per-cell search: in an enclosed region of k cells, every cell
searches all k without finding the border, k^2 steps, so a 4,851-cell comb costs it over 20
million steps against one pass over the board. The big regions are tree-shaped (combs), so a
solver's recursive search stays a few hundred calls deep, which fits the browser's Java and C++
call stacks; snakes, where the recursion is as deep as the region is big, stay small."""

import random


def rows(*lines):
    """["XOX", "OXO"] -> [["X", "O", "X"], ["O", "X", "O"]]: boards are easier to read as text."""
    return [list(line) for line in lines]


def filled(m, n, ch):
    return [[ch] * n for _ in range(m)]


def rings(n):
    """Concentric squares, alternately "O" and "X", starting with "O" on the border."""
    return [
        ["O" if min(r, c, n - 1 - r, n - 1 - c) % 2 == 0 else "X" for c in range(n)]
        for r in range(n)
    ]


def snake(n, opening):
    """A corridor of "O" winding through a board of "X", one cell in from the border; with
    `opening`, its last cell breaks through to the bottom edge."""
    board = filled(n, n, "X")
    path_rows = range(1, n - 1, 2)
    for i, r in enumerate(path_rows):
        for c in range(1, n - 1):
            board[r][c] = "O"
        if r + 2 < n - 1:
            board[r + 1][n - 2 if i % 2 == 0 else 1] = "O"
    if opening:
        board[n - 1][1] = "O"
        board[n - 2][1] = "O"
    return board


def enclosed_comb(n):
    """One big comb of "O" that never touches the border: a spine along row 1 and a tooth down
    every other column, stopping one row short of the bottom edge."""
    board = filled(n, n, "X")
    for c in range(1, n - 1):
        board[1][c] = "O"
    for c in range(1, n - 1, 2):
        for r in range(2, n - 1):
            board[r][c] = "O"
    return board


def interlocking_combs(n):
    """Two combs whose teeth alternate. The top one hangs from the border row, so it stays; the
    bottom one stands on row n - 2, never touching the border, so it is captured."""
    board = filled(n, n, "X")
    board[0] = ["O"] * n
    for c in range(1, n - 1):
        board[n - 2][c] = "O"
    for c in range(1, n - 1, 4):
        for r in range(1, n - 3):
            board[r][c] = "O"  # top comb's teeth stop two rows above the bottom spine
    for c in range(3, n - 1, 4):
        for r in range(2, n - 2):
            board[r][c] = "O"  # bottom comb's teeth stop one row below the top spine
    return board


def random_board(seed, m, n, o_share):
    rng = random.Random(seed)
    return [["O" if rng.random() < o_share else "X" for _ in range(n)] for _ in range(m)]


SHOWN = [
    {
        "name": "Example 1",
        "args": (rows("XXXXX", "XOOXX", "XXOXO", "XOXXO", "XXXOX"),),
        "expect": rows("XXXXX", "XXXXX", "XXXXO", "XXXXO", "XXXOX"),
    },
    {
        "name": "Example 2",
        "args": (rows("XXXXX", "XOXOX", "XOXOX", "XOOOX", "XXXOX"),),
        "expect": rows("XXXXX", "XOXOX", "XOXOX", "XOOOX", "XXXOX"),
    },
    {
        "name": "Example 3",
        "args": (rows("OXX", "XOX", "XXX"),),
        "expect": rows("OXX", "XXX", "XXX"),
    },
]

HIDDEN = [
    {"name": "one X", "args": ([["X"]],), "expect": [["X"]]},
    {"name": "one O", "args": ([["O"]],), "expect": [["O"]]},
    {"name": "one row", "args": (rows("OXOOX"),), "expect": rows("OXOOX")},
    {"name": "one column", "args": (rows("X", "O", "O", "X"),), "expect": rows("X", "O", "O", "X")},
    {"name": "2 x 2, all O", "args": (filled(2, 2, "O"),), "expect": filled(2, 2, "O")},
    {"name": "all O: every cell reaches the border", "args": (filled(4, 5, "O"),)},
    {"name": "all X", "args": (filled(3, 4, "X"),)},
    {"name": "a single O in the middle", "args": (rows("XXX", "XOX", "XXX"),)},
    {"name": "rings: the outer O ring stays, the inner ones go", "args": (rings(9),)},
    {"name": "a winding corridor that reaches the edge", "args": (snake(15, True),)},
    {"name": "a winding corridor that doesn't", "args": (snake(15, False),)},
    {"name": "random 10 x 10, half O", "args": (random_board(222, 10, 10, 0.5),)},
    {"name": "random 20 x 25, 60% O", "args": (random_board(223, 20, 25, 0.6),)},
    {"name": "an enclosed comb, 100 x 100", "args": (enclosed_comb(100),), "limit_ms": 100},
    {
        "name": "two interlocking combs, 100 x 100",
        "args": (interlocking_combs(100),),
        "limit_ms": 100,
    },
]


def brute(board):
    """For every "O", search its region; capture it if the search never reaches the border.
    Decide every cell on the original board, then flip."""
    m, n = len(board), len(board[0])
    captured = []
    for r0 in range(m):
        for c0 in range(n):
            if board[r0][c0] != "O":
                continue
            seen = {(r0, c0)}
            stack = [(r0, c0)]
            escapes = False
            while stack and not escapes:
                r, c = stack.pop()
                if r in (0, m - 1) or c in (0, n - 1):
                    escapes = True
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if (
                        0 <= nr < m
                        and 0 <= nc < n
                        and board[nr][nc] == "O"
                        and (nr, nc) not in seen
                    ):
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            if not escapes:
                captured.append((r0, c0))
    out = [row[:] for row in board]
    for r, c in captured:
        out[r][c] = "X"
    return out


def random_cases(rng: random.Random):
    for _ in range(250):
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        share = rng.choice((0.3, 0.5, 0.7))
        yield ([["O" if rng.random() < share else "X" for _ in range(n)] for _ in range(m)],)
