"""Tests for Sum of Two Integers. Expected outputs come from solution.py, checked against brute(),
which uses the + the solver may not.

No test has a time limit: the carry loop runs at most 32 rounds, and no plausible approach is
slower. No test can check the operators either, in any language: a solution that returns a + b
passes. The tests catch what goes wrong with the bitwise method itself, above all a Python loop
that never ends on negative numbers because nothing keeps the values to 32 bits."""

import random

SHOWN = [
    {"name": "Example 1", "args": (11, 7), "expect": 18},
    {"name": "Example 2", "args": (-12, 4), "expect": -8},
    {"name": "Example 3", "args": (25, -25), "expect": 0},
]

HIDDEN = [
    {"name": "zero plus zero", "args": (0, 0), "expect": 0},
    {"name": "zero plus a positive number", "args": (0, 123), "expect": 123},
    {"name": "a negative number plus zero", "args": (-77, 0), "expect": -77},
    {"name": "-1 + 1: the carry runs through all 32 bits", "args": (-1, 1), "expect": 0},
    {"name": "both negative", "args": (-6, -9), "expect": -15},
    {"name": "positive plus negative, negative sum", "args": (100, -357), "expect": -257},
    {"name": "positive plus negative, positive sum", "args": (10**9, -1), "expect": 999_999_999},
    {
        "name": "a long carry chain: (2^29 - 1) + 1",
        "args": (536_870_911, 1),
        "expect": 536_870_912,
    },
    {"name": "no carries at all", "args": (357_913_941, 715_827_882), "expect": 1_073_741_823},
    {"name": "a carry from every 1 bit", "args": (715_827_882, 715_827_882)},
    {"name": "a number plus itself", "args": (12_345, 12_345), "expect": 24_690},
    {"name": "the largest sum", "args": (10**9, 10**9), "expect": 2 * 10**9},
    {"name": "the most negative sum", "args": (-(10**9), -(10**9)), "expect": -2 * 10**9},
]


def brute(a, b):
    return a + b


def random_cases(rng: random.Random):
    for _ in range(100):
        yield (rng.randint(-20, 20), rng.randint(-20, 20))
    for _ in range(100):
        yield (rng.randint(-(10**9), 10**9), rng.randint(-(10**9), 10**9))
