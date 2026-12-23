"""Tests for Reverse Vowels of a String. Expected outputs come from solution.py, checked against
brute(). Collecting the vowels and writing them back is also O(n), and even rebuilding the string
on every swap runs at C speed, so no time limit separates the approaches: the large inputs check
correctness only."""

import random
import string

SHOWN = [
    {"name": "Example 1", "args": ("education",), "expect": "odicatuen"},
    {"name": "Example 2", "args": ("Rhythm",), "expect": "Rhythm"},
    {"name": "Example 3", "args": ("Ice cream",), "expect": "ace creIm"},
]

TEXT_CHARS = string.ascii_letters + string.digits + " .,!?'-"


def text(n: int, seed: int, alphabet: str = TEXT_CHARS) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(alphabet) for _ in range(n))


HIDDEN = [
    {"name": "one vowel", "args": ("a",), "expect": "a"},
    {"name": "one consonant", "args": ("b",), "expect": "b"},
    {"name": "only vowels", "args": ("aeiou",), "expect": "uoiea"},
    {"name": "only uppercase vowels", "args": ("AEIOU",), "expect": "UOIEA"},
    {"name": "two vowels, different case", "args": ("aA",), "expect": "Aa"},
    {"name": "punctuation, no vowels", "args": ("xyz!?",), "expect": "xyz!?"},
    {"name": "one vowel in the middle", "args": ("bcadf",), "expect": "bcadf"},
    {"name": "vowels at both ends", "args": ("abcde",), "expect": "ebcda"},
    {"name": "y is not a vowel", "args": ("yummy",), "expect": "yummy"},
    {"name": "odd number of vowels", "args": ("ukulele",), "expect": "ekelulu"},
    {"name": "digits and spaces between", "args": ("a1 e2 i3",), "expect": "i1 e2 a3"},
    {"name": "all one vowel", "args": ("oooo",), "expect": "oooo"},
    {"name": "20,000 vowels", "args": (text(20_000, 951, "aeiouAEIOU"),)},
    {"name": "30,000 characters of text", "args": (text(30_000, 952),)},
]


def brute(s):
    """Collect the vowels, then write them back in reverse order."""
    vowels = [c for c in s if c in "aeiouAEIOU"]
    return "".join(vowels.pop() if c in "aeiouAEIOU" else c for c in s)


def random_cases(rng: random.Random):
    for _ in range(250):
        alphabet = rng.choice(["abeiu", "aAbB eE", TEXT_CHARS])
        yield ("".join(rng.choice(alphabet) for _ in range(rng.randint(1, 12))),)
