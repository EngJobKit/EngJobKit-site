"""Tests for Integer to Roman. Expected outputs come from solution.py, checked against brute().

Every approach writes at most 15 symbols in O(1) time, so no test has a time limit: they check
correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": (1776,), "expect": "MDCCLXXVI"},
    {"name": "Example 2", "args": (49,), "expect": "XLIX"},
    {"name": "Example 3", "args": (3608,), "expect": "MMMDCVIII"},
]

HIDDEN = [
    {"name": "the smallest number", "args": (1,), "expect": "I"},
    {"name": "three ones", "args": (3,), "expect": "III"},
    {"name": "four", "args": (4,), "expect": "IV"},
    {"name": "nine", "args": (9,), "expect": "IX"},
    {"name": "five then a pair", "args": (14,), "expect": "XIV"},
    {"name": "every place a nine", "args": (999,), "expect": "CMXCIX"},
    {"name": "every place a four", "args": (444,), "expect": "CDXLIV"},
    {"name": "round thousands", "args": (2000,), "expect": "MM"},
    {"name": "zeros in the middle", "args": (1005,), "expect": "MV"},
    {"name": "every symbol once", "args": (1666,), "expect": "MDCLXVI"},
    {"name": "the longest numeral", "args": (3888,), "expect": "MMMDCCCLXXXVIII"},
    {"name": "the largest number", "args": (3999,), "expect": "MMMCMXCIX"},
    {"name": "five hundred", "args": (500,), "expect": "D"},
]


def digit(d: int, one: str, five: str, ten: str) -> str:
    """One decimal digit in its place's symbols, by the statement's four cases."""
    if d == 9:
        return one + ten
    if d >= 5:
        return five + one * (d - 5)
    if d == 4:
        return one + five
    return one * d


def brute(num):
    return (
        digit(num // 1000, "M", "", "")
        + digit(num // 100 % 10, "C", "D", "M")
        + digit(num // 10 % 10, "X", "L", "C")
        + digit(num % 10, "I", "V", "X")
    )


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (rng.randint(1, 3999),)
