"""Tests for Minimum Flips to Make a OR b Equal to c. Expected outputs come from solution.py,
checked against brute(), which tries all four settings of every bit column.

No test has a time limit: the answer takes one step per bit, about 30, and no plausible approach
is slower in a way a limit could catch. The tests check correctness, including the 1s of a or b
above the highest 1 of c."""

import random

SHOWN = [
    {"name": "Example 1", "args": (10, 3, 6), "expect": 3},
    {"name": "Example 2", "args": (5, 5, 2), "expect": 5},
    {"name": "Example 3", "args": (8, 1, 9), "expect": 0},
]

HIDDEN = [
    {"name": "all zero", "args": (0, 0, 0), "expect": 0},
    {"name": "all equal", "args": (9, 9, 9), "expect": 0},
    {"name": "already equal, no shared bits", "args": (12, 3, 15), "expect": 0},
    {"name": "c is 0: clear every 1", "args": (7, 12, 0), "expect": 5},
    {"name": "a and b are 0: set every 1 of c", "args": (0, 0, 21), "expect": 3},
    {"name": "a has a 1 above c's highest bit", "args": (8, 0, 1), "expect": 2},
    {"name": "b has 1s above c's highest bit", "args": (1, 48, 1), "expect": 2},
    {"name": "both 1 where c is 0", "args": (6, 6, 1), "expect": 5},
    {"name": "c only adds bits", "args": (1, 2, 7), "expect": 1},
    {"name": "large and equal", "args": (10**9, 10**9, 10**9), "expect": 0},
    {"name": "large a and b, c is 0", "args": (10**9, 10**9, 0), "expect": 26},
    {"name": "2^29 in both, c = 2^29 - 1", "args": (2**29, 2**29, 2**29 - 1), "expect": 31},
    {"name": "large mixed values", "args": (999_999_999, 123_456_789, 536_870_912)},
]


def brute(a, b, c):
    """For every bit column, try all four settings of a's and b's bits whose OR is c's bit, and
    keep the cheapest."""
    total = 0
    for i in range(31):
        bit_a, bit_b, bit_c = (a >> i) & 1, (b >> i) & 1, (c >> i) & 1
        total += min(
            (x != bit_a) + (y != bit_b) for x in (0, 1) for y in (0, 1) if (x | y) == bit_c
        )
    return total


def random_cases(rng: random.Random):
    for _ in range(120):
        yield (rng.randint(0, 63), rng.randint(0, 63), rng.randint(0, 63))
    for _ in range(80):
        yield (rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9))
