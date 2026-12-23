"""Tests for Snakes and Ladders. Expected outputs come from solution.py, checked against brute(),
which relaxes every square's move count until nothing changes.

The board has at most 400 squares, so any polynomial method is fast; what the time-limited tests
reject is trying every sequence of moves (naive() below), which is what a BFS without a visited
set or a DFS without memory does: 6^k sequences after k moves. They use 20 x 20 boards that need
many moves, or can't be finished at all."""

import random


def make_board(n, jumps):
    """The board list for an n x n board with the given {square: destination} jumps."""
    board = [[-1] * n for _ in range(n)]
    for square, dest in jumps.items():
        row_from_bottom, offset = divmod(square - 1, n)
        col = offset if row_from_bottom % 2 == 0 else n - 1 - offset
        board[n - 1 - row_from_bottom][col] = dest
    return board


def random_board(n, count, seed, wall_at=None):
    """`count` random ladders and snakes on an n x n board. With wall_at, the six squares from
    wall_at on are all snakes back to square 2, so nothing gets past them."""
    rng = random.Random(seed)
    last = n * n
    jumps = {}
    for _ in range(count):
        square = rng.randint(2, last - 1)
        dest = rng.randint(2, last)
        if dest != square:
            jumps[square] = dest
    if wall_at:
        for square in range(wall_at, wall_at + 6):
            jumps[square] = 2
    return make_board(n, jumps)


def squares_of(board):
    """{square: destination} for a board: the zigzag, undone."""
    n = len(board)
    jump = {}
    for i, row in enumerate(reversed(board)):
        for j, value in enumerate(row if i % 2 == 0 else row[::-1]):
            if value != -1:
                jump[i * n + j + 1] = value
    return jump


SHOWN = [
    {
        "name": "Example 1",
        "args": ([[-1, 6, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, 14, -1]],),
        "expect": 2,
    },
    {
        "name": "Example 2",
        "args": ([[-1, -1, -1, -1], [-1, -1, -1, 16], [-1, -1, -1, -1], [-1, 12, -1, -1]],),
        "expect": 2,
    },
    {
        "name": "Example 3",
        "args": ([[-1, -1, -1, 2], [2, 2, 2, 2], [2, -1, -1, -1], [-1, -1, -1, -1]],),
        "expect": -1,
    },
]

HIDDEN = [
    {"name": "2 x 2, no ladders or snakes", "args": (make_board(2, {}),), "expect": 1},
    {"name": "3 x 3, no ladders or snakes", "args": (make_board(3, {}),), "expect": 2},
    {"name": "6 x 6, no ladders or snakes", "args": (make_board(6, {}),), "expect": 6},
    {"name": "a ladder from square 2 to the end", "args": (make_board(5, {2: 25}),), "expect": 1},
    {
        "name": "a ladder ends on a snake's head: you stay at the top",
        "args": (make_board(5, {2: 20, 20: 1}),),
        "expect": 2,
    },
    {
        "name": "going down a snake is part of the fastest route",
        "args": (make_board(6, {**dict.fromkeys(range(3, 9), 15), 18: 4, 9: 36}),),
        "expect": 3,
    },
    {
        "name": "climbing the biggest ladder first is not fastest",
        "args": (make_board(5, {2: 12, 8: 25}),),
        "expect": 2,
    },
    {
        "name": "a ladder into a wall of snakes",
        "args": (make_board(5, {2: 18, **dict.fromkeys(range(19, 25), 1)}),),
        "expect": -1,
    },
    {
        "name": "every square from 2 on is a snake or ladder",
        "args": (make_board(3, {2: 8, 3: 5, 4: 2, 5: 7, 6: 3, 7: 4, 8: 6}),),
    },
    {"name": "20 x 20, no ladders or snakes", "args": (make_board(20, {}),), "expect": 67},
    {"name": "20 x 20 with 40 random ladders and snakes", "args": (random_board(20, 40, 7),)},
    {
        "name": "20 x 20 with 10 ladders and snakes, many moves",
        "args": (random_board(20, 10, 3),),
        "limit_ms": 500,
    },
    {
        "name": "20 x 20, a wall of snakes near the end",
        "args": (random_board(20, 30, 11, wall_at=390),),
        "expect": -1,
        "limit_ms": 500,
    },
]


def brute(board):
    """Start with 0 moves for square 1 and infinity elsewhere, and keep relaxing: if square s
    takes k moves, everything one move from s takes at most k + 1. Stop when nothing changes."""
    n = len(board)
    last = n * n
    jump = squares_of(board)
    inf = float("inf")
    best = [inf] * (last + 1)
    best[1] = 0
    changed = True
    while changed:
        changed = False
        for s in range(1, last + 1):
            if best[s] == inf:
                continue
            for t in range(s + 1, min(s + 6, last) + 1):
                t = jump.get(t, t)
                if best[s] + 1 < best[t]:
                    best[t] = best[s] + 1
                    changed = True
    return -1 if best[last] == inf else best[last]


def naive(board):
    """Try every sequence of moves of length 0, 1, 2, ... until one reaches the end: the work of
    a BFS without a visited set (6^k sequences after k moves), as iterative deepening so that it
    doesn't run out of memory first."""
    n = len(board)
    last = n * n
    jump = squares_of(board)

    def reaches(square, moves_left):
        if square == last:
            return True
        if moves_left == 0:
            return False
        for t in range(square + 1, min(square + 6, last) + 1):
            if reaches(jump.get(t, t), moves_left - 1):
                return True
        return False

    for k in range(last):
        if reaches(1, k):
            return k
    return -1


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(2, 5)
        last = n * n
        jumps = {}
        for _ in range(rng.randint(0, last // 2)):
            square = rng.randint(2, last - 1)
            dest = rng.randint(1, last)
            if dest != square:
                jumps[square] = dest
        yield (make_board(n, jumps),)
