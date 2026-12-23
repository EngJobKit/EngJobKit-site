"""Tests for Add Binary. Expected outputs come from solution.py, checked against brute(), which
converts both strings to integers, adds them and converts back.

No test has a time limit. That conversion is O(n) in Python, whose integers have no size limit,
so no limit tells it from adding digit by digit; the tests check correctness only. The inputs of
70 digits and more are too long for a 64-bit integer, so in Java and C++ they do catch a
solution that parses the strings as numbers."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("1011", "110"), "expect": "10001"},
    {"name": "Example 2", "args": ("1111", "1"), "expect": "10000"},
    {"name": "Example 3", "args": ("0", "0"), "expect": "0"},
]


def binary(length: int, seed: int) -> str:
    """A random binary string of the given length with no leading zero."""
    rng = random.Random(seed)
    return "1" + "".join(rng.choice("01") for _ in range(length - 1))


HIDDEN = [
    {"name": "zero plus one", "args": ("0", "1"), "expect": "1"},
    {"name": "one plus zero", "args": ("1", "0"), "expect": "1"},
    {"name": "one plus one", "args": ("1", "1"), "expect": "10"},
    {"name": "zero plus a longer number", "args": ("0", "101101"), "expect": "101101"},
    {"name": "a is shorter than b", "args": ("10", "110101"), "expect": "110111"},
    {"name": "no carries at all", "args": ("1010", "101"), "expect": "1111"},
    {"name": "a carry through all of b", "args": ("1", "1111111"), "expect": "10000000"},
    {"name": "all ones plus all ones", "args": ("11111111", "11111111"), "expect": "111111110"},
    {"name": "70 digits each: too long for 64 bits", "args": (binary(70, 1), binary(70, 2))},
    {"name": "10,000 ones plus one", "args": ("1" * 10_000, "1"), "expect": "1" + "0" * 10_000},
    {"name": "10,000 digits each", "args": (binary(10_000, 3), binary(10_000, 4))},
    {"name": "10,000 digits plus 3", "args": ("101", binary(10_000, 5))},
]


def brute(a, b):
    """Python's integers have no size limit. Base-2 conversions are exempt from Python's limit on
    converting long numbers to and from strings."""
    return bin(int(a, 2) + int(b, 2))[2:]


def random_cases(rng: random.Random):
    for _ in range(200):
        a = "0" if rng.random() < 0.1 else "1" + "".join(rng.choices("01", k=rng.randint(0, 11)))
        b = "0" if rng.random() < 0.1 else "1" + "".join(rng.choices("01", k=rng.randint(0, 11)))
        yield (a, b)
