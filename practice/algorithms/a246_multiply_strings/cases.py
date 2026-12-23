"""Tests for Multiply Strings. Expected outputs come from solution.py, checked against brute(),
which multiplies Python ints.

No test has a time limit. At 200 digits, digit-by-digit multiplication is 40,000 steps, and the
slower paper method (a row per digit, then adding the rows) is only a few times more, too close
for a limit to separate. Converting the whole strings with int() is forbidden by the statement,
but Python's ints are unlimited, so no test can catch it. The tests check correctness only."""

import random


def digits(rng, length):
    """A random number with exactly `length` digits (no leading zero)."""
    return str(rng.randint(1, 9)) + "".join(str(rng.randint(0, 9)) for _ in range(length - 1))


SHOWN = [
    {"name": "Example 1", "args": ("12", "34"), "expect": "408"},
    {"name": "Example 2", "args": ("7", "0"), "expect": "0"},
    {"name": "Example 3", "args": ("456", "78"), "expect": "35568"},
]

HIDDEN = [
    {"name": "zero times zero", "args": ("0", "0"), "expect": "0"},
    {"name": "zero times a long number", "args": ("0", "98765432109876543210"), "expect": "0"},
    {"name": "one times a number", "args": ("1", "987654321"), "expect": "987654321"},
    {"name": "a carry makes a new digit", "args": ("5", "2"), "expect": "10"},
    {"name": "the product is one digit short of m + n", "args": ("99", "9"), "expect": "891"},
    {"name": "carries all the way", "args": ("999", "999"), "expect": "998001"},
    {"name": "trailing zeros", "args": ("100", "1000"), "expect": "100000"},
    {"name": "past 32 bits", "args": ("123456789", "987654321"), "expect": "121932631112635269"},
    {"name": "past 64 bits", "args": ("9" * 20, "9" * 20)},
    {"name": "one digit times 200 digits", "args": ("7", digits(random.Random(1), 200))},
    {"name": "200 nines times 200 nines", "args": ("9" * 200, "9" * 200)},
    {"name": "two powers of ten", "args": ("1" + "0" * 199, "1" + "0" * 199)},
    {
        "name": "200 random digits each",
        "args": (digits(random.Random(2), 200), digits(random.Random(3), 200)),
    },
]


def brute(num1, num2):
    """What the statement forbids, and the obvious check: Python ints have no size limit."""
    return str(int(num1) * int(num2))


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = []
        for _ in range(2):
            nums.append("0" if rng.random() < 0.1 else digits(rng, rng.randint(1, 12)))
        yield tuple(nums)
