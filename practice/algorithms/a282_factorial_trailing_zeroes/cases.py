"""Tests for Factorial Trailing Zeroes. Expected outputs come from solution.py, checked against
brute(), which computes n! and strips its zeros.

No test has a time limit. With n at most 10^4, Python computes n! exactly in a few tens of
milliseconds, so no limit tells that approach from the O(log n) count. The tests check
correctness only; in Java and C++, n! overflows a long from n = 21, so there the large tests do
catch the direct approach."""

import random

SHOWN = [
    {"name": "Example 1", "args": (12,), "expect": 2},
    {"name": "Example 2", "args": (4,), "expect": 0},
    {"name": "Example 3", "args": (26,), "expect": 6},
]

HIDDEN = [
    {"name": "0! is 1", "args": (0,), "expect": 0},
    {"name": "n = 1", "args": (1,), "expect": 0},
    {"name": "the first 5", "args": (5,), "expect": 1},
    {"name": "just below 10", "args": (9,), "expect": 1},
    {"name": "n = 10", "args": (10,), "expect": 2},
    {"name": "just below 25", "args": (24,), "expect": 4},
    {"name": "25 adds two zeros", "args": (25,), "expect": 6},
    {"name": "just below 125", "args": (124,), "expect": 28},
    {"name": "125 adds three zeros", "args": (125,), "expect": 31},
    {"name": "just below 625", "args": (624,), "expect": 152},
    {"name": "625 adds four zeros", "args": (625,), "expect": 156},
    {"name": "n = 1,000", "args": (1000,), "expect": 249},
    {"name": "a power of 5: 3,125", "args": (3125,), "expect": 781},
    {"name": "n = 9,999", "args": (9999,), "expect": 2495},
    {"name": "the largest n: 10,000", "args": (10_000,), "expect": 2499},
]


def brute(n):
    """Multiply out n! (Python's integers don't overflow) and count the zeros at its end. Not
    str(f): Python refuses to convert an integer of more than 4,300 digits to a string."""
    f = 1
    for i in range(2, n + 1):
        f *= i
    zeros = 0
    while f % 10 == 0:
        f //= 10
        zeros += 1
    return zeros


def random_cases(rng: random.Random):
    for n in range(130):
        yield (n,)
    for _ in range(70):
        yield (rng.randint(130, 3000),)
