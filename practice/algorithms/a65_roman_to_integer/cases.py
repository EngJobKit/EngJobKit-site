"""Tests for Roman to Integer. Expected outputs come from solution.py, checked against brute().

The input is at most 15 characters and every approach is O(n), so no test has a time limit: they
check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("XXVII",), "expect": 27},
    {"name": "Example 2", "args": ("CDXLIV",), "expect": 444},
    {"name": "Example 3", "args": ("MCMLXXXIV",), "expect": 1984},
]

HIDDEN = [
    {"name": "one symbol", "args": ("I",), "expect": 1},
    {"name": "the largest symbol alone", "args": ("M",), "expect": 1000},
    {"name": "one subtractive pair", "args": ("IV",), "expect": 4},
    {"name": "pair at the start", "args": ("XCVIII",), "expect": 98},
    {"name": "pair at the end", "args": ("MMXIV",), "expect": 2014},
    {"name": "three pairs, all nines", "args": ("CMXCIX",), "expect": 999},
    {"name": "every symbol once, descending", "args": ("MDCLXVI",), "expect": 1666},
    {"name": "repeats only", "args": ("MMMCCCXXXIII",), "expect": 3333},
    {"name": "the largest numeral", "args": ("MMMCMXCIX",), "expect": 3999},
    {"name": "the longest numeral (15 symbols)", "args": ("MMMDCCCLXXXVIII",), "expect": 3888},
    {"name": "pair then a smaller symbol", "args": ("XLIX",), "expect": 49},
    {"name": "D and L with repeats", "args": ("DCCCLXX",), "expect": 870},
]

# Every numeral from 1 to 3999 built digit by digit from fixed tables: an independent check.
ONES = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
TENS = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
HUNDREDS = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
THOUSANDS = ["", "M", "MM", "MMM"]


def to_roman(n: int) -> str:
    return THOUSANDS[n // 1000] + HUNDREDS[n // 100 % 10] + TENS[n // 10 % 10] + ONES[n % 10]


VALUE_OF = {to_roman(n): n for n in range(1, 4000)}


def brute(s):
    return VALUE_OF[s]


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (to_roman(rng.randint(1, 3999)),)
