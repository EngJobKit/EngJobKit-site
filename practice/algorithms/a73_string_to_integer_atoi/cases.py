"""Tests for String to Integer (atoi). Expected outputs come from solution.py, checked against
brute(), which parses with a regular expression and Python's int().

The input is at most 200 characters and every approach is one pass, so no test has a time limit:
they check correctness, with most of the hidden tests on the 32-bit clamping edges."""

import random
import re

INT_MAX, INT_MIN = 2**31 - 1, -(2**31)

SHOWN = [
    {"name": "Example 1", "args": ("   -0072 apples",), "expect": -72},
    {"name": "Example 2", "args": ("+15.9kg",), "expect": 15},
    {"name": "Example 3", "args": ("volume 11",), "expect": 0},
    {"name": "Example 4", "args": ("98765432100",), "expect": INT_MAX},
]

HIDDEN = [
    {"name": "empty string", "args": ("",), "expect": 0},
    {"name": "only spaces", "args": ("     ",), "expect": 0},
    {"name": "a sign and nothing else", "args": ("+",), "expect": 0},
    {"name": "two signs", "args": ("+-12",), "expect": 0},
    {"name": "a space after the sign", "args": ("- 12",), "expect": 0},
    {"name": "minus zero", "args": ("-0",), "expect": 0},
    {"name": "zero, then a space before more digits", "args": (" +0 123",), "expect": 0},
    {"name": "exactly 2^31 - 1", "args": ("2147483647",), "expect": INT_MAX},
    {"name": "2^31, one too big", "args": ("2147483648",), "expect": INT_MAX},
    {"name": "exactly -2^31", "args": ("-2147483648",), "expect": INT_MIN},
    {"name": "-2^31 - 1, one too small", "args": ("-2147483649",), "expect": INT_MIN},
    {"name": "-(2^31 - 1), just inside", "args": ("-2147483647",), "expect": -INT_MAX},
    {"name": "20 nines", "args": ("9" * 20,), "expect": INT_MAX},
    {
        "name": "190 leading zeros, then 42",
        "args": ("  +" + "0" * 190 + "42",),
        "expect": 42,
    },
    {"name": "minus and 199 nines", "args": ("-" + "9" * 199,), "expect": INT_MIN},
]


def brute(s):
    match = re.match(r" *([+-]?[0-9]+)", s)
    if not match:
        return 0
    return max(INT_MIN, min(INT_MAX, int(match.group(1))))


def random_cases(rng: random.Random):
    for _ in range(300):  # short strings from the allowed characters, often digit-heavy
        alphabet = rng.choice([" +-0123456789a.", "  -+0012", "0123456789"])
        yield ("".join(rng.choice(alphabet) for _ in range(rng.randint(0, 14))),)
    for _ in range(200):  # numbers near the 32-bit limits, with random padding and tails
        value = rng.choice([INT_MAX, INT_MIN]) + rng.randint(-30, 30)
        if rng.random() < 0.2:
            value *= rng.randint(2, 10**6)
        text = str(value)
        if value >= 0 and rng.random() < 0.5:
            text = "+" + text
        text = " " * rng.randint(0, 3) + text.replace("-", "-" + "0" * rng.randint(0, 3), 1)
        yield (text + rng.choice(["", " ", "x", ".5", "9"]),)
