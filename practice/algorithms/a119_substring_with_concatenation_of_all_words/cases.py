"""Tests for Substring with Concatenation of All Words. The answer's order doesn't matter
("compare": "unordered")."""

import random
from collections import Counter

SHOWN = [
    {"name": "Example 1", "args": ("dogcatcatdog", ["cat", "dog"]), "expect": [0, 6]},
    {"name": "Example 2", "args": ("abababab", ["ab", "ba"]), "expect": []},
    {
        "name": "Example 3",
        "args": ("inkpenpeninkpen", ["pen", "ink", "pen"]),
        "expect": [0, 3, 6],
    },
]


def one_odd_word(n: int, w: int, k: int) -> tuple[str, list[str]]:
    """s is all a's except a final word of b's; words are k - 1 words of a's and one of b's. From
    every start the early-break brute force reads k - 1 words before failing: O(n·k)."""
    return "a" * (n - w) + "b" * w, ["a" * w] * (k - 1) + ["b" * w]


def random_pairs(n: int, k: int, seed: int) -> tuple[str, list[str]]:
    """Random a's and b's and k random two-letter words: plenty of matches at both offsets."""
    rng = random.Random(seed)
    s = "".join(rng.choice("ab") for _ in range(n))
    words = [rng.choice(["ab", "ba", "aa", "bb"]) for _ in range(k)]
    return s, words


HIDDEN = [
    {"name": "words longer than s", "args": ("ab", ["ab", "ab"]), "expect": []},
    {"name": "one word", "args": ("xabxab", ["ab"]), "expect": [1, 4]},
    {"name": "one-letter words", "args": ("abcba", ["a", "b", "c"]), "expect": [0, 2]},
    {"name": "repeated word, overlapping", "args": ("aaaaa", ["aa", "aa"]), "expect": [0, 1]},
    {"name": "start not a multiple of w", "args": ("xdogcat", ["cat", "dog"]), "expect": [1]},
    {"name": "one copy too many", "args": ("catcatdog", ["cat", "dog"]), "expect": [3]},
    {
        "name": "a non-word splits the matches",
        "args": ("catcatdogxyzdogcat", ["cat", "dog"]),
        "expect": [3, 12],
    },
    {
        "name": "non-word between two matches",
        "args": ("catxyzdogcatdog", ["cat", "dog"]),
        "expect": [6, 9],
    },
    {"name": "the whole string", "args": ("abcdef", ["ef", "ab", "cd"]), "expect": [0]},
    {"name": "no word appears", "args": ("zzzzzz", ["ab", "cd"]), "expect": []},
    {"name": "matches at both offsets", "args": ("abaaxabaa", ["ab", "aa"]), "expect": [0, 5]},
    {"name": "2,000 random letters, 8 words", "args": random_pairs(2_000, 8, seed=119)},
    {
        "name": "10,000 letters, 5,000 one-letter words",
        "args": one_odd_word(10_000, 1, 5_000),
        "limit_ms": 500,
    },
    {
        "name": "10,000 letters, 2,500 two-letter words",
        "args": one_odd_word(10_000, 2, 2_500),
        "limit_ms": 500,
    },
]


def brute(s, words):
    """Every start: cut its pieces, sort them, compare with the sorted words."""
    w, k = len(words[0]), len(words)
    target = sorted(words)
    return [
        i
        for i in range(len(s) - w * k + 1)
        if sorted(s[i + j * w : i + (j + 1) * w] for j in range(k)) == target
    ]


def naive(s, words):
    """The plausible O(n·k·w) approach: from each start, count pieces and stop at the first one
    that isn't needed."""
    w, k = len(words[0]), len(words)
    need = Counter(words)
    result = []
    for i in range(len(s) - w * k + 1):
        seen: Counter = Counter()
        for j in range(k):
            word = s[i + j * w : i + (j + 1) * w]
            if seen[word] >= need[word]:
                break
            seen[word] += 1
        else:
            result.append(i)
    return result


def random_cases(rng: random.Random):
    for _ in range(300):
        w = rng.randint(1, 3)
        alphabet = rng.choice(["ab", "abc"])
        words = ["".join(rng.choice(alphabet) for _ in range(w)) for _ in range(rng.randint(1, 3))]
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 14)))
        yield (s, words)
