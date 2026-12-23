"""Tests for Plus One. Expected outputs come from solution.py, checked against brute().

No test has a time limit: every reasonable approach is O(n). The long inputs check correctness
where converting to a built-in integer breaks: 20 digits overflow 64 bits in Java and C++, and
Python refuses to convert a string of more than 4,300 digits to an int (a guard against slow
conversions), so the 5,000- and 10,000-digit tests reject that shortcut in every language."""

import random
import sys

SHOWN = [
    {"name": "Example 1", "args": ([4, 3, 7],), "expect": [4, 3, 8]},
    {"name": "Example 2", "args": ([2, 9, 9],), "expect": [3, 0, 0]},
    {"name": "Example 3", "args": ([9, 9],), "expect": [1, 0, 0]},
]


def random_digits(n: int, seed: int, trailing_nines: int) -> list[int]:
    """n digits: random, with no leading zero, ending in the given number of 9s after a digit
    that isn't 9 (so the carry stops exactly there)."""
    rng = random.Random(seed)
    body = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(n - trailing_nines - 2)]
    return body + [rng.randint(0, 8)] + [9] * trailing_nines


HIDDEN = [
    {"name": "zero", "args": ([0],), "expect": [1]},
    {"name": "one digit, no carry", "args": ([8],), "expect": [9]},
    {"name": "a single 9", "args": ([9],), "expect": [1, 0]},
    {"name": "zeros at the end", "args": ([1, 0, 0, 0],), "expect": [1, 0, 0, 1]},
    {"name": "the carry stops in the middle", "args": ([5, 8, 9, 9],), "expect": [5, 9, 0, 0]},
    {"name": "the carry reaches the first digit", "args": ([1, 9, 9, 9],), "expect": [2, 0, 0, 0]},
    {"name": "a 9 that isn't at the end", "args": ([9, 0, 9],), "expect": [9, 1, 0]},
    {
        "name": "the largest signed 64-bit number",
        "args": ([int(c) for c in str(2**63 - 1)],),
        "expect": [int(c) for c in str(2**63)],
    },
    {"name": "twenty 9s", "args": ([9] * 20,), "expect": [1] + [0] * 20},
    {"name": "5,000 nines", "args": ([9] * 5000,), "expect": [1] + [0] * 5000},
    {"name": "10,000 digits, the carry stops early", "args": (random_digits(10_000, 105, 3),)},
    {"name": "10,000 digits, a 1 then 9s", "args": ([1] + [9] * 9999,)},
]


def brute(digits):
    """Through Python's unlimited integers, with the 4,300-digit conversion guard lifted."""
    limit = sys.get_int_max_str_digits()
    sys.set_int_max_str_digits(0)
    try:
        return [int(c) for c in str(int("".join(map(str, digits))) + 1)]
    finally:
        sys.set_int_max_str_digits(limit)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 8)
        digits = [rng.choice((0, 1, 5, 8, 9, 9, 9)) for _ in range(n)]
        if digits[0] == 0 and n > 1:
            digits[0] = rng.randint(1, 9)  # no leading zero, except the number 0 itself
        yield (digits,)
