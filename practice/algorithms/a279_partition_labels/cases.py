"""Tests for Partition Labels. Expected outputs come from solution.py, checked against brute(),
which cuts at every place where no letter appears on both sides."""

import random
import string
from collections import Counter

SHOWN = [
    {"name": "Example 1", "args": ("abacdcdeff",), "expect": [3, 4, 1, 2]},
    {"name": "Example 2", "args": ("racecar",), "expect": [7]},
    {"name": "Example 3", "args": ("abc",), "expect": [1, 1, 1]},
]


def blocks(count: int, size: int, seed: int) -> str:
    """`count` blocks of about `size` letters; block k mixes only letters 2k and 2k + 1, so the
    pieces are (almost always) the blocks."""
    rng = random.Random(seed)
    out = []
    for k in range(count):
        pair = string.ascii_lowercase[2 * k : 2 * k + 2]
        out.append("".join(rng.choice(pair) for _ in range(rng.randint(size // 2, size * 3 // 2))))
    return "".join(out)


def mixed_then_run(n: int, seed: int) -> str:
    """n random letters from a to y, then n copies of z: two long pieces."""
    rng = random.Random(seed)
    return "".join(rng.choice(string.ascii_lowercase[:25]) for _ in range(n)) + "z" * n


HIDDEN = [
    {"name": "one letter", "args": ("q",), "expect": [1]},
    {"name": "one letter repeated", "args": ("zzzz",), "expect": [4]},
    {"name": "every letter once", "args": (string.ascii_lowercase,), "expect": [1] * 26},
    {"name": "pairs side by side", "args": ("aabbcc",), "expect": [2, 2, 2]},
    {"name": "nested spans", "args": ("abccba",), "expect": [6]},
    {"name": "spans that overlap in a chain", "args": ("abacbdcd",), "expect": [8]},
    {"name": "a later letter pushes the end further", "args": ("abcadbe",), "expect": [6, 1]},
    {"name": "a single letter first", "args": ("zabab",), "expect": [1, 4]},
    {"name": "a single letter last", "args": ("ababz",), "expect": [4, 1]},
    {"name": "a block inside a block", "args": ("abbbcccbbba",), "expect": [11]},
    {"name": "about 20,000 letters in 13 blocks", "args": (blocks(13, 1_500, 279),)},
    {"name": "20,000 letters, two long pieces", "args": (mixed_then_run(10_000, 280),)},
]


def brute(s):
    """A cut between s[:p] and s[p:] is allowed when no letter appears on both sides. Cutting
    at every allowed place gives the most pieces (any valid answer only cuts at allowed places,
    and all of them can be used together). `right` counts the letters still to the right."""
    right = Counter(s)
    left = set()
    sizes, start = [], 0
    for p in range(1, len(s) + 1):
        left.add(s[p - 1])
        right[s[p - 1]] -= 1
        if all(right[ch] == 0 for ch in left):
            sizes.append(p - start)
            start = p
            left = set()  # letters before this cut can't appear again
    return sizes


def random_cases(rng: random.Random):
    for _ in range(300):
        letters = string.ascii_lowercase[: rng.randint(1, 6)]
        yield ("".join(rng.choice(letters) for _ in range(rng.randint(1, 12))),)
