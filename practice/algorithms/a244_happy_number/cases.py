"""Tests for Happy Number. Expected outputs come from solution.py, checked against brute(), which
remembers every number it has seen.

No test has a time limit: every starting number drops below 1,000 after one step, and the chain
reaches 1 or repeats within a few dozen steps, so the set and the two-pointer versions take
microseconds alike. The tests check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": (23,), "expect": True},
    {"name": "Example 2", "args": (11,), "expect": False},
    {"name": "Example 3", "args": (1,), "expect": True},
]

HIDDEN = [
    {"name": "a happy single digit", "args": (7,), "expect": True},
    {"name": "an unhappy single digit", "args": (3,), "expect": False},
    {"name": "a number on the loop itself", "args": (4,), "expect": False},
    {"name": "the loop's last number, 20", "args": (20,), "expect": False},
    {"name": "145, on the loop", "args": (145,), "expect": False},
    {"name": "a power of ten", "args": (100,), "expect": True},
    {"name": "a billion", "args": (1_000_000_000,), "expect": True},
    {"name": "seven ones", "args": (1_111_111,), "expect": True},
    {"name": "a long way to 1", "args": (78_999,), "expect": True},
    {"name": "nine nines", "args": (999_999_999,), "expect": False},
    {"name": "the largest input, 2^31 - 1", "args": (2_147_483_647,), "expect": False},
    {"name": "the largest happy input", "args": (2_147_483_645,), "expect": True},
]


def digit_square_sum(x):
    return sum(int(d) ** 2 for d in str(x))


def brute(n):
    """Follow the chain, remembering every number seen, until it reaches 1 or repeats."""
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = digit_square_sum(n)
    return n == 1


def random_cases(rng: random.Random):
    for n in range(1, 201):
        yield (n,)
    for _ in range(200):
        yield (rng.randint(1, rng.choice([10**4, 10**7, 2**31 - 1])),)
