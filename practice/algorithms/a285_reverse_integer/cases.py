"""Tests for Reverse Integer. Expected outputs come from solution.py, checked against brute(),
which reverses the digits as a string.

No test has a time limit: there are at most 10 digits. The tests also can't tell whether a
solution kept to 32-bit values; they check the answers only. The smallest input, -2^31, is
tested: its reversal overflows, so the answer is 0, and a solution that takes abs(x) first
gets it wrong in Java and C++."""

import random

SHOWN = [
    {"name": "Example 1", "args": (3018,), "expect": 8103},
    {"name": "Example 2", "args": (-560,), "expect": -65},
    {"name": "Example 3", "args": (1_999_999_999,), "expect": 0},
]

HIDDEN = [
    {"name": "zero", "args": (0,), "expect": 0},
    {"name": "one negative digit", "args": (-7,), "expect": -7},
    {"name": "a trailing zero", "args": (10,), "expect": 1},
    {"name": "negative with trailing zeros", "args": (-100,), "expect": -1},
    {"name": "a billion", "args": (1_000_000_000,), "expect": 1},
    {"name": "the largest input: 2^31 - 1", "args": (2_147_483_647,), "expect": 0},
    {"name": "-(2^31 - 1)", "args": (-2_147_483_647,), "expect": 0},
    {"name": "the smallest input: -2^31", "args": (-2_147_483_648,), "expect": 0},
    {"name": "the largest reversal that fits", "args": (1_463_847_412,), "expect": 2_147_483_641},
    {
        "name": "the most negative reversal that fits",
        "args": (-1_463_847_412,),
        "expect": -2_147_483_641,
    },
    {"name": "overflows only at the last digit", "args": (1_563_847_412,), "expect": 0},
    {"name": "negative, overflows at the last digit", "args": (-1_563_847_412,), "expect": 0},
    {"name": "ten digits that fit reversed", "args": (1_000_000_002,), "expect": 2_000_000_001},
    {"name": "ten digits that don't", "args": (1_000_000_003,), "expect": 0},
    {"name": "negative, ten digits that fit", "args": (-2_147_483_412,), "expect": -2_143_847_412},
    {"name": "a palindrome", "args": (12321,), "expect": 12321},
]

INT_MAX = 2**31 - 1


def brute(x):
    r = int(str(abs(x))[::-1])
    r = -r if x < 0 else r
    return r if -INT_MAX - 1 <= r <= INT_MAX else 0


def random_cases(rng: random.Random):
    for _ in range(80):
        yield (rng.randint(-INT_MAX, INT_MAX),)
    for _ in range(60):
        yield (rng.randint(-99_999, 99_999),)
    for _ in range(60):  # ten digits starting 1 or 2, where overflow happens
        x = rng.randint(1_000_000_000, INT_MAX)
        yield (x if rng.random() < 0.5 else -x,)
