"""Tests for Reverse Bits. Expected outputs come from solution.py, checked against brute(), which
reverses the 32-character binary string.

No test has a time limit: every approach takes about 32 steps, so the tests check correctness
only. Values from 2^31 up make the Java and C++ starter code take and return a 64-bit integer
holding the unsigned value."""

import random

SHOWN = [
    {"name": "Example 1", "args": (6,), "expect": 1_610_612_736},
    {"name": "Example 2", "args": (1,), "expect": 2_147_483_648},
    {"name": "Example 3", "args": (4_294_901_760,), "expect": 65535},
]

HIDDEN = [
    {"name": "zero", "args": (0,), "expect": 0},
    {"name": "only the top bit: 2^31", "args": (2**31,), "expect": 1},
    {"name": "all 32 bits", "args": (2**32 - 1,), "expect": 2**32 - 1},
    {"name": "the two lowest bits", "args": (3,), "expect": 3_221_225_472},
    {"name": "the largest signed value, 2^31 - 1", "args": (2**31 - 1,), "expect": 2**32 - 2},
    {"name": "the low half: 0x0000FFFF", "args": (0x0000FFFF,), "expect": 0xFFFF0000},
    {"name": "alternating: 0xAAAAAAAA", "args": (0xAAAAAAAA,), "expect": 0x55555555},
    {"name": "alternating: 0x55555555", "args": (0x55555555,), "expect": 0xAAAAAAAA},
    {"name": "a bit palindrome: 0x80000001", "args": (0x80000001,), "expect": 0x80000001},
    {"name": "nibbles: 0x0F0F0F0F", "args": (0x0F0F0F0F,), "expect": 0xF0F0F0F0},
    {"name": "0x12345678", "args": (0x12345678,), "expect": 0x1E6A2C48},
    {"name": "3,000,000,000", "args": (3_000_000_000,)},
]


def brute(n):
    return int(f"{n:032b}"[::-1], 2)


def random_cases(rng: random.Random):
    for n in range(40):
        yield (n,)
    for _ in range(160):
        yield (rng.randint(0, 2**32 - 1),)
