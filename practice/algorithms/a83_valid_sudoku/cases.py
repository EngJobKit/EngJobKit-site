"""Tests for Valid Sudoku. Expected outputs come from solution.py, checked against brute(), which
checks the 27 rows, columns and boxes one at a time.

The board is always 9 x 9, so every approach finishes at once and no test has a time limit: the
tests check correctness only."""

import random


def parse(*rows: str) -> list[list[str]]:
    """A board from nine strings of nine characters, '.' for an empty cell."""
    return [list(row) for row in rows]


def place(board: list[list[str]], *cells: tuple[int, int, str]) -> list[list[str]]:
    """A copy of board with the digit d written at each (r, c, d)."""
    out = [row[:] for row in board]
    for r, c, d in cells:
        out[r][c] = d
    return out


EMPTY = parse(*["." * 9] * 9)
EXAMPLE = parse(
    ".96....7.",
    ".......69",
    ".....82..",
    "6.32....5",
    ".2.5476..",
    "..4....9.",
    "..872..5.",
    "..2....8.",
    "..5.8....",
)
SOLVED = parse(
    "896412573",
    "241375869",
    "537968214",
    "683291745",
    "129547638",
    "754836192",
    "918724356",
    "472653981",
    "365189427",
)

SHOWN = [
    {"name": "Example 1", "args": (EXAMPLE,), "expect": True},
    {"name": "Example 2", "args": (place(EXAMPLE, (2, 1, "6")),), "expect": False},
    {"name": "Example 3", "args": (place(EXAMPLE, (1, 4, "4")),), "expect": False},
]

HIDDEN = [
    {"name": "empty board", "args": (EMPTY,), "expect": True},
    {"name": "a single digit", "args": (place(EMPTY, (4, 4, "5")),), "expect": True},
    {"name": "a solved board", "args": (SOLVED,), "expect": True},
    {
        "name": "a solved board with one cell changed",
        "args": (place(SOLVED, (3, 5, "9")),),
        "expect": False,
    },
    {
        "name": "repeat in the bottom row only",
        "args": (place(EMPTY, (8, 0, "3"), (8, 8, "3")),),
        "expect": False,
    },
    {
        "name": "repeat in the middle column only",
        "args": (place(EMPTY, (0, 4, "7"), (8, 4, "7")),),
        "expect": False,
    },
    {
        "name": "repeat in the bottom-right box only",
        "args": (place(EMPTY, (6, 6, "9"), (8, 8, "9")),),
        "expect": False,
    },
    {
        "name": "repeat in a row and a box at once",
        "args": (place(EMPTY, (4, 3, "1"), (4, 5, "1")),),
        "expect": False,
    },
    {
        "name": "the same digit once in every box",
        "args": (
            place(
                EMPTY,
                *[(r, c, "5") for r, c in [(0, 0), (1, 3), (2, 6), (3, 1), (4, 4)]],
                *[(r, c, "5") for r, c in [(5, 7), (6, 2), (7, 5), (8, 8)]],
            ),
        ),
        "expect": True,
    },
    {
        # (r // 3) + (c // 3) would put all three cells in "box 2".
        "name": "the same digit in boxes 2, 4 and 6",
        "args": (place(EMPTY, (0, 7, "6"), (4, 4, "6"), (8, 1, "6")),),
        "expect": True,
    },
    {
        "name": "diagonal neighbours across a box corner",
        "args": (place(EMPTY, (2, 2, "4"), (3, 3, "4"), (5, 5, "8"), (6, 6, "8")),),
        "expect": True,
    },
    {
        # Cell (0, 8) can only be a 9, and column 8 already has one: no rule is broken yet.
        "name": "valid but impossible to finish",
        "args": (place(parse("12345678.", *["." * 9] * 8), (4, 8, "9")),),
        "expect": True,
    },
    {
        "name": "the clash is the last cell read",
        "args": (place(EXAMPLE, (8, 8, "9")),),
        "expect": False,
    },
    {
        "name": "a nearly finished board",
        "args": (place(SOLVED, (0, 0, "."), (2, 4, "."), (4, 4, "."), (7, 1, "."), (8, 8, ".")),),
        "expect": True,
    },
]

UNITS = (
    [[(r, c) for c in range(9)] for r in range(9)]
    + [[(r, c) for r in range(9)] for c in range(9)]
    + [
        [(top + i, left + j) for i in range(3) for j in range(3)]
        for top in (0, 3, 6)
        for left in (0, 3, 6)
    ]
)


def brute(board):
    """Check the 9 rows, 9 columns and 9 boxes separately: no group may repeat a digit."""
    for unit in UNITS:
        digits = [board[r][c] for r, c in unit if board[r][c] != "."]
        if len(digits) != len(set(digits)):
            return False
    return True


def random_cases(rng: random.Random):
    for _ in range(100):
        # Scattered random digits: valid when sparse, usually invalid when denser.
        board = [row[:] for row in EMPTY]
        for _ in range(rng.randint(1, 14)):
            board[rng.randrange(9)][rng.randrange(9)] = str(rng.randint(1, 9))
        yield (board,)
    for _ in range(100):
        # Part of the solved board (always valid), sometimes with one cell overwritten.
        board = [[d if rng.random() < 0.4 else "." for d in row] for row in SOLVED]
        if rng.random() < 0.6:
            board[rng.randrange(9)][rng.randrange(9)] = str(rng.randint(1, 9))
        yield (board,)
