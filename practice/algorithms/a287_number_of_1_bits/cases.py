"""Tests for Number of 1 Bits. Expected outputs come from solution.py, checked against brute(),
which counts the 1s in bin(n).

No test has a time limit: a number has at most 32 bits, so checking every bit and clearing one 1
at a time both take a handful of steps. The tests check correctness only. Values from 2^31 up make
the Java and C++ starter code take n as a 64-bit integer holding the unsigned value."""

import random

SHOWN = [
    {"name": "Example 1", "args": (22,), "expect": 3},
    {"name": "Example 2", "args": (4096,), "expect": 1},
    {"name": "Example 3", "args": (4_294_967_294,), "expect": 31},
]

HIDDEN = [
    {"name": "zero", "args": (0,), "expect": 0},
    {"name": "one", "args": (1,), "expect": 1},
    {"name": "eight 1s: 255", "args": (255,), "expect": 8},
    {"name": "a power of two: 2^20", "args": (1 << 20,), "expect": 1},
    {"name": "the largest signed 32-bit value, 2^31 - 1", "args": (2**31 - 1,), "expect": 31},
    {"name": "only the top bit: 2^31", "args": (2**31,), "expect": 1},
    {"name": "the top and bottom bits", "args": (2**31 + 1,), "expect": 2},
    {"name": "all 32 bits: 2^32 - 1", "args": (2**32 - 1,), "expect": 32},
    {"name": "alternating, starting with 1: 0xAAAAAAAA", "args": (0xAAAAAAAA,), "expect": 16},
    {"name": "alternating, starting with 0: 0x55555555", "args": (0x55555555,), "expect": 16},
    {"name": "1,000,000,007", "args": (1_000_000_007,)},
    {"name": "3,000,000,000", "args": (3_000_000_000,)},
]


def brute(n):
    return bin(n).count("1")


def random_cases(rng: random.Random):
    for n in range(64):
        yield (n,)
    for _ in range(136):
        yield (rng.randint(0, 2**32 - 1),)
