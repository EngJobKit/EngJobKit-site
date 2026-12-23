"""Tests for Zigzag Conversion. Expected outputs come from solution.py, checked against brute(),
which draws the full grid.

Even the full grid is at most 1,000 x 1,000 cells here, which Python fills quickly, so no test has
a time limit: they check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("ALGORITHMS", 3), "expect": "ARMLOIHSGT"},
    {"name": "Example 2", "args": ("ZIGZAGGING", 4), "expect": "ZGIGIGANZG"},
    {"name": "Example 3", "args": ("HELLO", 1), "expect": "HELLO"},
]

ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ,."


def text(n: int, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(ALPHABET) for _ in range(n))


HIDDEN = [
    {"name": "one character, one row", "args": ("A", 1), "expect": "A"},
    {"name": "one character, many rows", "args": ("A", 1000), "expect": "A"},
    {"name": "two rows", "args": ("ABCDEF", 2), "expect": "ACEBDF"},
    {"name": "as many rows as characters", "args": ("ABCD", 4), "expect": "ABCD"},
    {"name": "more rows than characters", "args": ("CAT", 5), "expect": "CAT"},
    {"name": "one character past the bottom", "args": ("ABCDE", 4), "expect": "ABCED"},
    {"name": "exactly one cycle", "args": ("ABCDEF", 4), "expect": "ABFCED"},
    {"name": "punctuation and case", "args": ("Hi,There.", 3)},
    {"name": "1,000 characters, 1 row", "args": (text(1000, 70), 1)},
    {"name": "1,000 characters, 2 rows", "args": (text(1000, 71), 2)},
    {"name": "1,000 characters, 7 rows", "args": (text(1000, 72), 7)},
    {"name": "1,000 characters, 500 rows", "args": (text(1000, 73), 500)},
    {"name": "1,000 characters, 999 rows", "args": (text(1000, 74), 999)},
]


def brute(s, numRows):
    """Draw the zigzag on a full grid (numRows x len(s)), then read it row by row."""
    if numRows == 1:
        return s
    grid = [[""] * len(s) for _ in range(numRows)]
    r = c = 0
    down = True
    for ch in s:
        grid[r][c] = ch
        if r == 0:
            down = True
        elif r == numRows - 1:
            down = False
        if down:
            r += 1
        else:
            r, c = r - 1, c + 1
    return "".join("".join(row) for row in grid)


def random_cases(rng: random.Random):
    for _ in range(300):
        s = "".join(rng.choice("abcXY,.") for _ in range(rng.randint(1, 20)))
        yield (s, rng.randint(1, 8))
