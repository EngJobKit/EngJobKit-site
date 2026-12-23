"""Tests for Sqrt(x). Expected outputs come from solution.py, checked against brute(), which uses
math.isqrt (exact for any integer; the solver may not use it, but the tests may).

There is no time-limited test: counting up to the root of the largest input takes about 46,000
steps, a few milliseconds, so no fair limit separates O(sqrt x) from O(log x). Nor can a test see
a call to a built-in square root. The cases check correctness at the boundaries instead."""

import math
import random

TOP = 2**31 - 1  # the largest input; its root is 46,340

SHOWN = [
    {"name": "Example 1", "args": (25,), "expect": 5},
    {"name": "Example 2", "args": (20,), "expect": 4},
    {"name": "Example 3", "args": (99,), "expect": 9},
]

HIDDEN = [
    {"name": "zero", "args": (0,), "expect": 0},
    {"name": "one", "args": (1,), "expect": 1},
    {"name": "two", "args": (2,), "expect": 1},
    {"name": "three", "args": (3,), "expect": 1},
    {"name": "four", "args": (4,), "expect": 2},
    {"name": "eight", "args": (8,), "expect": 2},
    {"name": "fifteen, one below a square", "args": (15,), "expect": 3},
    {"name": "a million", "args": (1_000_000,), "expect": 1000},
    {"name": "a billion", "args": (10**9,), "expect": 31_622},
    {"name": "the largest square that fits", "args": (46_340 * 46_340,), "expect": 46_340},
    {"name": "one below the largest square", "args": (46_340 * 46_340 - 1,), "expect": 46_339},
    {"name": "the largest input", "args": (TOP,), "expect": 46_340},
]


def brute(x):
    return math.isqrt(x)


def random_cases(rng: random.Random):
    for _ in range(150):
        yield (rng.randint(0, 200),)
    for _ in range(100):  # near a perfect square, on either side
        r = rng.randint(1, 46_340)
        yield (min(TOP, max(0, r * r + rng.randint(-1, 1))),)
    for _ in range(100):
        yield (rng.randint(0, TOP),)
