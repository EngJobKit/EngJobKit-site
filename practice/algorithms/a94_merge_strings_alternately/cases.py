"""Tests for Merge Strings Alternately. Expected outputs come from solution.py, checked against
brute(). Every reasonable solution is linear and the words are short, so these tests check
correctness only."""

import random
import string


def word(n: int, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(n))


SHOWN = [
    {"name": "Example 1", "args": ("ace", "bdf"), "expect": "abcdef"},
    {"name": "Example 2", "args": ("hi", "there"), "expect": "htihere"},
    {"name": "Example 3", "args": ("wxyz", "q"), "expect": "wqxyz"},
]

HIDDEN = [
    {"name": "one letter each", "args": ("a", "b"), "expect": "ab"},
    {"name": "word1 longer by one", "args": ("abc", "de"), "expect": "adbec"},
    {"name": "word2 longer by one", "args": ("ab", "cde"), "expect": "acbde"},
    {"name": "word1 is one letter", "args": ("a", "bcdef"), "expect": "abcdef"},
    {"name": "word2 is one letter", "args": ("abcdef", "z"), "expect": "azbcdef"},
    {"name": "the same word twice", "args": ("abc", "abc"), "expect": "aabbcc"},
    {"name": "one letter repeated", "args": ("aaa", "bbbb"), "expect": "abababb"},
    {"name": "100 letters and 1", "args": (word(100, 941), "z")},
    {"name": "1 letter and 100", "args": ("z", word(100, 942))},
    {"name": "100 letters each", "args": (word(100, 943), word(100, 944))},
    {"name": "100 letters and 37", "args": (word(100, 945), word(37, 946))},
]


def brute(word1, word2):
    """Take turns; when it's a word's turn but that word is used up, the other word goes."""
    merged, i, j, turn = [], 0, 0, 1
    while i < len(word1) or j < len(word2):
        if (turn == 1 and i < len(word1)) or j == len(word2):
            merged.append(word1[i])
            i += 1
        else:
            merged.append(word2[j])
            j += 1
        turn = 3 - turn  # 1 -> 2 -> 1 ...
    return "".join(merged)


def random_cases(rng: random.Random):
    for _ in range(200):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(1, 8)))
        b = "".join(rng.choice("xyz") for _ in range(rng.randint(1, 8)))
        yield (a, b)
