"""Tests for Ransom Note. Expected outputs come from solution.py, checked against brute()."""

import random
import string
from collections import Counter

SHOWN = [
    {"name": "Example 1", "args": ("cab", "abacus"), "expect": True},
    {"name": "Example 2", "args": ("letter", "trellis"), "expect": False},
    {"name": "Example 3", "args": ("noon", "onion"), "expect": True},
]


def letters(n: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return [rng.choice(string.ascii_lowercase) for _ in range(n)]


def a_to_z_against_z_to_a(n: int, seed: int) -> tuple[str, str]:
    """The note in a-to-z order and the magazine (the same letters) in z-to-a order: crossing
    the note's letters off the magazine searches past most of the magazine for each one."""
    chars = letters(n, seed)
    return "".join(sorted(chars)), "".join(sorted(chars, reverse=True))


def one_z_short(n: int, seed: int) -> tuple[str, str]:
    """Like a_to_z_against_z_to_a, but the magazine trades one z for an a. The note's z's come
    last, so crossing letters off only fails at the very end."""
    note, magazine = a_to_z_against_z_to_a(n, seed)
    assert magazine[0] == "z"
    return note, magazine[1:] + "a"


HIDDEN = [
    {"name": "one letter, present", "args": ("a", "a"), "expect": True},
    {"name": "one letter, missing", "args": ("a", "b"), "expect": False},
    {"name": "needs two copies, has one", "args": ("aa", "ab"), "expect": False},
    {"name": "needs two copies, has two", "args": ("aa", "aab"), "expect": True},
    {"name": "note longer than the magazine", "args": ("abc", "ab"), "expect": False},
    {"name": "identical strings", "args": ("hello", "hello"), "expect": True},
    {"name": "the magazine is the note reversed", "args": ("stressed", "desserts"), "expect": True},
    {"name": "letters spread through the magazine", "args": ("zoo", "abcozdefo"), "expect": True},
    {"name": "only the last letter is missing", "args": ("abcz", "aabbccyy"), "expect": False},
    {
        "name": "the whole alphabet",
        "args": (string.ascii_lowercase, string.ascii_lowercase[::-1] + "xyz"),
        "expect": True,
    },
    {"name": "50 a's from 49", "args": ("a" * 50, "a" * 49 + "b" * 10), "expect": False},
    {
        "name": "30,000 letters, every one available",
        "args": a_to_z_against_z_to_a(30_000, 74),
        "limit_ms": 500,
    },
    {"name": "30,000 letters, one z short", "args": one_z_short(30_000, 74), "limit_ms": 500},
]


def brute(ransomNote, magazine):
    # Counter subtraction keeps only the positive counts: what the magazine can't supply.
    return not (Counter(ransomNote) - Counter(magazine))


def naive(ransomNote, magazine):
    """The O(n · m) approach the large tests must reject: cross each letter of the note off a
    list of the magazine's letters (list.remove searches from the front)."""
    rest = list(magazine)
    for ch in ransomNote:
        if ch not in rest:
            return False
        rest.remove(ch)
    return True


def random_cases(rng: random.Random):
    for _ in range(150):  # unrelated strings over a small alphabet
        note = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 6)))
        magazine = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 10)))
        yield (note, magazine)
    for _ in range(150):  # the magazine holds the note, plus extras, sometimes minus a letter
        note = "".join(rng.choice("abc") for _ in range(rng.randint(1, 6)))
        chars = list(note) + [rng.choice("abcd") for _ in range(rng.randint(0, 4))]
        if rng.random() < 0.5:
            chars.pop(rng.randrange(len(chars)))
        if not chars:
            chars = [rng.choice("abcd")]
        rng.shuffle(chars)
        yield (note, "".join(chars))
