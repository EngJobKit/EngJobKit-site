"""Tests for Palindrome Number. Expected outputs come from solution.py, checked against brute(),
which compares the decimal string with its reverse.

No test has a time limit: a 32-bit number has at most 10 digits, so every approach takes
microseconds. The follow-up (no string conversion) can't be checked by a test either. The tests
leave out x = -2^31, an unremarkable negative, so that the generated Java and C++ code keeps a
32-bit int x."""

import random

SHOWN = [
    {"name": "Example 1", "args": (4554,), "expect": True},
    {"name": "Example 2", "args": (-88,), "expect": False},
    {"name": "Example 3", "args": (560,), "expect": False},
]

HIDDEN = [
    {"name": "zero", "args": (0,), "expect": True},
    {"name": "one digit", "args": (7,), "expect": True},
    {"name": "ten: a trailing zero", "args": (10,), "expect": False},
    {"name": "a hundred", "args": (100,), "expect": False},
    {"name": "two equal digits", "args": (11,), "expect": True},
    {"name": "zeros in the middle", "args": (1001,), "expect": True},
    {"name": "zeros in the middle, not a palindrome", "args": (1_000_021,), "expect": False},
    {"name": "odd length", "args": (12321,), "expect": True},
    {"name": "even length", "args": (123321,), "expect": True},
    {"name": "only the middle pair differs", "args": (123421,), "expect": False},
    {"name": "ten digits", "args": (1_000_000_001,), "expect": True},
    {"name": "the largest palindrome that fits", "args": (2_147_447_412,), "expect": True},
    {"name": "the largest input, 2^31 - 1", "args": (2_147_483_647,), "expect": False},
    {"name": "its full reverse would overflow", "args": (1_999_999_999,), "expect": False},
    {"name": "minus a palindrome", "args": (-2_147_447_412,), "expect": False},
]


def brute(x):
    """Compare the decimal string with its reverse; a minus sign never matches."""
    s = str(x)
    return s == s[::-1]


def random_cases(rng: random.Random):
    for _ in range(150):
        yield (rng.randint(-(2**31) + 1, 2**31 - 1),)
    for _ in range(150):
        # Build a palindrome from a random half, sometimes with a middle digit, sometimes
        # negated or with one digit changed.
        half = str(rng.randint(1, 99999))
        middle = str(rng.randint(0, 9)) if rng.random() < 0.5 else ""
        s = half + middle + half[::-1]
        if rng.random() < 0.3:
            i = rng.randrange(len(s))
            s = s[:i] + str((int(s[i]) + 1) % 10) + s[i + 1 :]
        x = int(s)
        if x > 2**31 - 1:
            continue
        yield (-x if rng.random() < 0.2 else x,)
    for x in range(0, 120):
        yield (x,)
