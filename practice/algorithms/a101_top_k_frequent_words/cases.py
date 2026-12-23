"""Tests for Top K Frequent Words. The answer is unique (ties go to the alphabetically first
word) and its order matters, so outputs are compared exactly. Expected outputs come from
solution.py, checked against brute()."""

import itertools
import random
import string
from collections import Counter

SHOWN = [
    {
        "name": "Example 1",
        "args": (["red", "blue", "red", "green", "blue", "red"], 2),
        "expect": ["red", "blue"],
    },
    {
        "name": "Example 2",
        "args": (["pear", "fig", "kiwi", "fig", "pear", "kiwi", "plum"], 3),
        "expect": ["fig", "kiwi", "pear"],
    },
    {
        "name": "Example 3",
        "args": (["b", "ab", "a", "ab", "b", "a"], 2),
        "expect": ["a", "ab"],
    },
]

THREE_LETTERS = ["".join(t) for t in itertools.product(string.ascii_lowercase, repeat=3)]


def mostly_singles(seed: int) -> tuple[list[str], int]:
    """13,000 three-letter words: twelve used 3 to 8 times, about 12,900 used once. With about
    12,900 distinct words, counting each one with words.count rescans the list 12,900 times."""
    rng = random.Random(seed)
    distinct = rng.sample(THREE_LETTERS, 12_912)
    words = distinct[12:]
    for i, w in enumerate(distinct[:12]):
        words += [w] * (3 + i // 2)  # pairs of equal counts: ties inside the answer
    rng.shuffle(words)
    return words, 10


def tie_at_the_cut(seed: int) -> tuple[list[str], int]:
    """13,000 words: 1,000 used twice and 11,000 used once, with k = 2,000. The answer is the
    1,000 doubles, then the alphabetically first 1,000 of the 11,000 singles: only the tie-break
    decides which of them make it. With 12,000 distinct words, words.count is too slow too."""
    rng = random.Random(seed)
    distinct = rng.sample(THREE_LETTERS, 12_000)
    words = distinct[:1000] * 2 + distinct[1000:]
    rng.shuffle(words)
    return words, 2000


HIDDEN = [
    {"name": "one word", "args": (["solo"], 1), "expect": ["solo"]},
    {"name": "one word, repeated", "args": (["echo", "echo", "echo"], 1), "expect": ["echo"]},
    {
        "name": "count beats the alphabet",
        "args": (["zebra", "zebra", "zebra", "apple", "apple", "mango"], 2),
        "expect": ["zebra", "apple"],
    },
    {
        "name": "a tie at the cut",
        "args": (["c", "b", "a", "c", "b", "a", "d"], 2),
        "expect": ["a", "b"],
    },
    {
        "name": "all counts equal, k is every word",
        "args": (["delta", "alpha", "charlie", "bravo"], 4),
        "expect": ["alpha", "bravo", "charlie", "delta"],
    },
    {
        "name": "a prefix comes first",
        "args": (["abc", "ab", "a", "abc", "ab", "a"], 3),
        "expect": ["a", "ab", "abc"],
    },
    {
        "name": "differ in the last letter",
        "args": (["abcdefghik", "abcdefghij", "abcdefghik", "abcdefghij"], 1),
        "expect": ["abcdefghij"],
    },
    {
        "name": "the most frequent comes last",
        "args": (["a", "b", "c", "d", "e", "e"], 1),
        "expect": ["e"],
    },
    {
        "name": "counts 1 to 5",
        "args": (["v"] * 5 + ["w"] * 4 + ["x"] * 3 + ["y"] * 2 + ["z"], 5),
        "expect": ["v", "w", "x", "y", "z"],
    },
    {
        "name": "counts 5 to 1, reverse alphabetical",
        "args": (["z"] * 5 + ["y"] * 4 + ["x"] * 3 + ["w"] * 2 + ["v"], 3),
        "expect": ["z", "y", "x"],
    },
    {
        "name": "mixed counts and ties",
        "args": (
            ["oak", "elm", "ash", "fir", "oak", "elm", "yew", "ash", "oak", "fir", "box"],
            4,
        ),
        "expect": ["oak", "ash", "elm", "fir"],
    },
    {"name": "13,000 words, k = 10", "args": mostly_singles(101), "limit_ms": 500},
    {
        "name": "13,000 words, k = 2,000, a tie at the cut",
        "args": tie_at_the_cut(102),
        "limit_ms": 500,
    },
]


def brute(words, k):
    counts = Counter(words)
    ranked = sorted(counts, key=lambda w: (-counts[w], w))
    return ranked[:k]


def naive(words, k):
    """The O(n²) one-liner the large tests must reject: words.count rescans the whole list for
    every distinct word."""
    return sorted(set(words), key=lambda w: (-words.count(w), w))[:k]


def random_cases(rng: random.Random):
    """Short words over a two-letter alphabet, so ties and shared prefixes are common."""
    for _ in range(300):
        words = [
            "".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))
            for _ in range(rng.randint(1, 12))
        ]
        yield (words, rng.randint(1, len(set(words))))
