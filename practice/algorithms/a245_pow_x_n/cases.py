"""Tests for Pow(x, n). The answer is a float, so checker.py accepts a relative error of 1e-5.
brute() multiplies exact fractions for |n| up to 2,000 and uses Python's float power beyond.

The time-limited tests use n = 2^31 - 1 and n = -2^31 with x close to 1, so the answer is an
ordinary number that has to be computed, not 0 or infinity. Multiplying |n| times (naive() below)
takes minutes; fast exponentiation takes about 31 squarings. Nothing can stop a solver from
calling the built-in power, so the tests can't enforce that rule."""

import random
from fractions import Fraction

SHOWN = [
    {"name": "Example 1", "args": (2.5, 3), "expect": 15.625},
    {"name": "Example 2", "args": (4.0, -2), "expect": 0.0625},
    {"name": "Example 3", "args": (-3.0, 3), "expect": -27.0},
]

HIDDEN = [
    {"name": "n = 0", "args": (7.25, 0), "expect": 1.0},
    {"name": "x = 0", "args": (0.0, 5), "expect": 0.0},
    {"name": "n = 1", "args": (-8.5, 1), "expect": -8.5},
    {"name": "n = -1", "args": (8.0, -1), "expect": 0.125},
    {"name": "a negative x, even power", "args": (-2.0, 10), "expect": 1024.0},
    {"name": "a negative x, negative odd power", "args": (-0.5, -5), "expect": -32.0},
    {"name": "the largest answer allowed", "args": (10.0, 10), "expect": 1e10},
    {"name": "a tiny answer, not 0", "args": (0.1, 10)},
    {"name": "x = 1, n = 2^31 - 1", "args": (1.0, 2**31 - 1), "expect": 1.0},
    {"name": "x = -1, n = -2^31", "args": (-1.0, -(2**31)), "expect": 1.0},
    {"name": "x = -1, n = 2^31 - 1", "args": (-1.0, 2**31 - 1), "expect": -1.0},
    {"name": "x = 2, n = -2^31: too small for a double", "args": (2.0, -(2**31)), "expect": 0.0},
    {"name": "x a little above 1, n = 2^31 - 1", "args": (1.00000001, 2**31 - 1)},
    {"name": "a negative x near -1, a large odd power", "args": (-1.0000001, 123_456_789)},
    {
        "name": "x a little above 1, n = -2^31",
        "args": (1.00000001, -(2**31)),
        "limit_ms": 500,
    },
    {
        "name": "x a little below 1, n = 2^31 - 1",
        "args": (0.99999999, 2**31 - 1),
        "limit_ms": 500,
    },
]


def brute(x, n):
    """Exact for |n| up to 2,000: multiply as fractions, then round once. Larger powers use
    Python's float power, which is accurate to about the last bit."""
    if abs(n) <= 2000:
        return float(Fraction(x) ** n)
    return x**n


def naive(x, n):
    """The plausible slow version: multiply |n| times, about two billion multiplications for the
    largest n."""
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    for _ in range(n):
        result *= x
    return result


def random_cases(rng: random.Random):
    count = 0
    while count < 300:
        if rng.random() < 0.7:
            x = round(rng.uniform(-3, 3), rng.randint(0, 3))
            n = rng.randint(-30, 30)
        else:  # x close to 1 or -1, n anywhere in the 32-bit range
            x = rng.choice([1, -1]) * (1 + rng.uniform(-1e-8, 1e-8))
            n = rng.randint(-(2**31), 2**31 - 1)
        if x == 0 and n <= 0:
            continue
        if x != 0 and not 1e-300 < abs(brute(x, n)) <= 1e10:
            continue
        count += 1
        yield (x, n)
