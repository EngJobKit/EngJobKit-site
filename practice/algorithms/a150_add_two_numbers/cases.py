"""Tests for Add Two Numbers. Each number is written as its digits, ones digit first; the method
returns the sum in the same form ("result": "listnode"). The long numbers test correctness, not
speed: in Python, converting to int and back is also fast at these sizes (see the explanation),
while in Java and C++ it overflows past 19 digits."""

import random


def digits(n: int, seed: int) -> list[int]:
    """A random n-digit number, ones digit first, with no leading zero."""
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n - 1)] + [rng.randint(1, 9)]


SHOWN = [
    {"name": "Example 1", "args": ([7, 3, 2], [5, 8]), "expect": [2, 2, 3]},
    {"name": "Example 2", "args": ([0], [0]), "expect": [0]},
    {"name": "Example 3", "args": ([9, 9, 9], [1]), "expect": [0, 0, 0, 1]},
]

HIDDEN = [
    {"name": "no carries", "args": ([1, 2, 3], [4, 5, 6]), "expect": [5, 7, 9]},
    {"name": "zero plus a number", "args": ([0], [3, 2, 1]), "expect": [3, 2, 1]},
    {"name": "short plus long", "args": ([1], [9, 9, 9, 9]), "expect": [0, 0, 0, 0, 1]},
    {"name": "longer first number", "args": ([2, 4, 6, 8], [8]), "expect": [0, 5, 6, 8]},
    {"name": "carry stops partway", "args": ([5, 6], [5, 3, 4]), "expect": [0, 0, 5]},
    {
        "name": "every column carries",
        "args": ([9, 9, 9, 9], [9, 9, 9, 9]),
        "expect": [8, 9, 9, 9, 1],
    },
    {"name": "single digits with a carry", "args": ([6], [7]), "expect": [3, 1]},
    {"name": "20 nines plus one (past 64 bits)", "args": ([9] * 20, [1]), "expect": [0] * 20 + [1]},
    {"name": "30-digit numbers", "args": (digits(30, 1501), digits(30, 1502))},
    {"name": "100-digit numbers", "args": (digits(100, 1503), digits(97, 1504))},
    {"name": "10,000-digit numbers", "args": (digits(10_000, 1505), digits(10_000, 1506))},
    {"name": "a carry through 10,000 nines", "args": ([9] * 10_000, [1])},
]


def brute(l1, l2):
    """Convert to Python ints (no size limit), add, and convert back. Arithmetic rather than
    int(str), which refuses numbers over 4,300 digits."""

    def to_int(ds):
        n = 0
        for d in reversed(ds):
            n = n * 10 + d
        return n

    total, out = to_int(l1) + to_int(l2), []
    while True:
        total, d = divmod(total, 10)
        out.append(d)
        if total == 0:
            return out


def random_number(rng: random.Random) -> list[int]:
    if rng.random() < 0.1:
        return [0]
    n = rng.randint(1, 8)
    return [rng.randint(0, 9) for _ in range(n - 1)] + [rng.randint(1, 9)]


def random_cases(rng: random.Random):
    for _ in range(250):
        yield (random_number(rng), random_number(rng))
