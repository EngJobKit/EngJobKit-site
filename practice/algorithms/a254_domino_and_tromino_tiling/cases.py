"""Tests for Domino and Tromino Tiling. Expected outputs come from solution.py, checked against
brute()."""

import random

MOD = 10**9 + 7

SHOWN = [
    {"name": "Example 1", "args": (2,), "expect": 2},
    {"name": "Example 2", "args": (4,), "expect": 11},
    {"name": "Example 3", "args": (1,), "expect": 1},
]

HIDDEN = [
    {"name": "n = 3", "args": (3,), "expect": 5},
    {"name": "n = 5", "args": (5,), "expect": 24},
    {"name": "n = 6", "args": (6,), "expect": 53},
    {"name": "n = 7", "args": (7,), "expect": 117},
    {"name": "n = 10", "args": (10,), "expect": 1255},
    {"name": "n = 20", "args": (20,)},
    {"name": "first answer past the modulus", "args": (28,)},
    {"name": "n = 60", "args": (60,)},
    {"name": "n = 500", "args": (500,)},
    # The plain recursion branches three ways per column: it never finishes for these.
    {"name": "n = 100", "args": (100,), "limit_ms": 500},
    {"name": "n = 1000, the largest", "args": (1000,), "limit_ms": 500},
]

# Every tile shape, as (column, row) offsets from the first cell it covers in column-major
# order (the cell placed first when the board is filled column by column, top to bottom).
SHAPES = [
    [(0, 0), (0, 1)],  # upright domino
    [(0, 0), (1, 0)],  # flat domino
    [(0, 0), (0, 1), (1, 0)],  # tromino: the 2x2 square without its bottom-right cell
    [(0, 0), (0, 1), (1, 1)],  # ... without its top-right cell
    [(0, 0), (1, 0), (1, 1)],  # ... without its bottom-left cell
    [(0, 0), (1, -1), (1, 0)],  # ... without its top-left cell
]


def brute(n):
    """Fill the board cell by cell in column-major order, always covering the first empty cell
    with every tile that fits there. Each tiling is built exactly once this way. The state is
    the set of cells already covered beyond the current one, so the count is exact (no modulo
    until the end)."""
    states = {frozenset(): 1}
    for p in range(2 * n):  # cell p is (column p // 2, row p % 2)
        nxt = {}
        for filled, ways in states.items():
            options = []
            if p in filled:
                options.append(filled - {p})
            else:
                c, r = divmod(p, 2)
                for shape in SHAPES:
                    cells = [2 * (c + dc) + r + dr for dc, dr in shape]
                    fits = all(0 <= c + dc < n and 0 <= r + dr < 2 for dc, dr in shape)
                    if fits and not filled.intersection(cells):
                        options.append((filled | set(cells)) - {p})
            for key in options:
                nxt[key] = nxt.get(key, 0) + ways
        states = nxt
    return states.get(frozenset(), 0) % MOD


def naive(n):
    """The two-state recurrence as plain recursion, without a memo: exponential."""

    def full(k):
        if k <= 1:
            return 1
        return full(k - 1) + full(k - 2) + 2 * part(k - 2)

    def part(k):
        if k == 0:
            return 0
        return full(k - 1) + part(k - 1)

    return full(n) % MOD


def random_cases(rng: random.Random):
    # Small boards, all of them, plus a few larger ones.
    for n in range(1, 41):
        yield (n,)
    for _ in range(20):
        yield (rng.randint(41, 300),)
