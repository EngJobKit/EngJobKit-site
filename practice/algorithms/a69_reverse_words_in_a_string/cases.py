"""Tests for Reverse Words in a String. Expected outputs come from solution.py, checked against
brute().

" ".join(reversed(s.split())) is O(n) and runs at C speed, so no time limit can tell it from the
in-place algorithm: the large tests check correctness only."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ("practice makes progress",),
        "expect": "progress makes practice",
    },
    {"name": "Example 2", "args": ("   rain   on the   roof  ",), "expect": "roof the on rain"},
    {"name": "Example 3", "args": ("solo",), "expect": "solo"},
]


def spaced_words(n_words: int, seed: int) -> str:
    """Random words of 1 to 7 characters, separated (and padded) by 1 to 4 spaces."""
    rng = random.Random(seed)
    alphabet = "abcdefgXYZ0123"
    out = [" " * rng.randint(0, 4)]
    for _ in range(n_words):
        out.append("".join(rng.choice(alphabet) for _ in range(rng.randint(1, 7))))
        out.append(" " * rng.randint(1, 4))
    return "".join(out)


HIDDEN = [
    {"name": "one letter", "args": ("a",), "expect": "a"},
    {"name": "one word, padded", "args": ("  solo  ",), "expect": "solo"},
    {"name": "two words", "args": ("ab cd",), "expect": "cd ab"},
    {"name": "many spaces between two words", "args": ("a     b",), "expect": "b a"},
    {"name": "leading spaces only", "args": ("   x y",), "expect": "y x"},
    {"name": "trailing spaces only", "args": ("x y   ",), "expect": "y x"},
    {"name": "digits and capitals", "args": ("Route 66 West",), "expect": "West 66 Route"},
    {"name": "the same forwards and backwards", "args": ("a b a",), "expect": "a b a"},
    {"name": "one-letter words", "args": ("a b c d e f",), "expect": "f e d c b a"},
    {"name": "a 10,000-letter word", "args": ("w" * 10_000,), "expect": "w" * 10_000},
    {
        "name": "two words, 9,998 spaces apart",
        "args": ("x" + " " * 9_998 + "y",),
        "expect": "y x",
    },
    {"name": "1,400 words, random spacing", "args": (spaced_words(1_400, 69),)},
    {"name": "1,300 words, random spacing", "args": (spaced_words(1_300, 70),)},
]


def brute(s):
    return " ".join(s.split()[::-1])


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 14)
        chars = [rng.choice("ab1  ") for _ in range(n)]
        chars[rng.randrange(n)] = rng.choice("abZ")  # at least one word
        yield ("".join(chars),)
