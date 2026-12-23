"""Tests for Length of Last Word. Expected outputs come from solution.py, checked against brute().

len(s.split()[-1]) runs at C speed and finishes 10^4 characters in microseconds, so no time limit
can separate it from the backward scan: the large tests check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("practice makes perfect",), "expect": 7},
    {"name": "Example 2", "args": ("  open the window   ",), "expect": 6},
    {"name": "Example 3", "args": ("hello",), "expect": 5},
]


def words(n_words: int, seed: int) -> str:
    """Random words of 1 to 8 letters, separated by 1 to 3 spaces."""
    rng = random.Random(seed)
    parts = []
    for _ in range(n_words):
        parts.append("".join(rng.choice("abcdefghij") for _ in range(rng.randint(1, 8))))
        parts.append(" " * rng.randint(1, 3))
    return "".join(parts[:-1])


HIDDEN = [
    {"name": "one letter", "args": ("a",), "expect": 1},
    {"name": "one letter, then a space", "args": ("a ",), "expect": 1},
    {"name": "spaces before the only word", "args": ("   ab",), "expect": 2},
    {"name": "the only word, wrapped in spaces", "args": ("  ab  ",), "expect": 2},
    {"name": "several spaces between words", "args": ("ab   cd ",), "expect": 2},
    {"name": "one-letter words", "args": ("a b c d e",), "expect": 1},
    {"name": "last word longer than the rest", "args": ("I am Spartacus",), "expect": 9},
    {"name": "capital letters", "args": ("Hello World",), "expect": 5},
    {"name": "a 10,000-letter word", "args": ("x" * 10_000,), "expect": 10_000},
    {
        "name": "a short word, then 9,997 spaces",
        "args": ("abc" + " " * 9_997,),
        "expect": 3,
    },
    {"name": "about 10,000 characters of words", "args": (words(1_450, 67) + "  final",)},
    {"name": "about 10,000 characters, trailing spaces", "args": (words(1_450, 68) + "   ",)},
]


def brute(s):
    return len(s.split()[-1])


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 12)
        chars = [rng.choice("ab  ") for _ in range(n)]
        chars[rng.randrange(n)] = rng.choice("ab")  # at least one word
        yield ("".join(chars),)
