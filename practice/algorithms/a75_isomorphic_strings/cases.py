"""Tests for Isomorphic Strings. Expected outputs come from solution.py, checked against brute()."""

import random
import string

SHOWN = [
    {"name": "Example 1", "args": ("noon", "abba"), "expect": True},
    {"name": "Example 2", "args": ("seen", "sean"), "expect": False},
    {"name": "Example 3", "args": ("dog", "egg"), "expect": False},
    {"name": "Example 4", "args": ("a+b=b+a", "x*y-y*x"), "expect": True},
]

ALPHABET = string.ascii_letters + string.digits  # 62 characters that need no JSON escaping


def renamed(n: int, seed: int) -> tuple[str, str]:
    """A random s of n characters and t = s with every character renamed by a random
    one-to-one map: isomorphic, so comparing every pair of positions finds nothing to stop at."""
    rng = random.Random(seed)
    s = "".join(rng.choice(ALPHABET) for _ in range(n))
    names = dict(zip(ALPHABET, rng.sample(ALPHABET, len(ALPHABET)), strict=True))
    return s, "".join(names[ch] for ch in s)


def collapse_at_the_end(n: int, seed: int) -> tuple[str, str]:
    """Like renamed(), but the last two characters of s are two new characters and the last two
    of t are one new character twice: the only bad pair of positions is the very last one."""
    s, t = renamed(n - 2, seed)
    return s + "!?", t + "##"


HIDDEN = [
    {"name": "one character each", "args": ("a", "b"), "expect": True},
    {"name": "identical strings", "args": ("abc", "abc"), "expect": True},
    {"name": "one character against four", "args": ("aaaa", "abcd"), "expect": False},
    {"name": "four characters against one", "args": ("abcd", "aaaa"), "expect": False},
    {"name": "one character repeated in both", "args": ("zzzz", "qqqq"), "expect": True},
    {"name": "two characters swapped", "args": ("ab", "ba"), "expect": True},
    {
        "name": "a character renamed twice, at the end",
        "args": ("abcdefghija", "klmnopqrstu"),
        "expect": False,
    },
    {
        "name": "two characters share a name, at the end",
        "args": ("abcdefghijk", "klmnopqrstk"),
        "expect": False,
    },
    {"name": "digits and punctuation", "args": ("12:21", "ab-ba"), "expect": True},
    {"name": "spaces are characters too", "args": ("a b a", "x.y.x"), "expect": True},
    {"name": "upper and lower case differ", "args": ("Aa", "bb"), "expect": False},
    {"name": "same counts, different shape", "args": ("aabb", "xyyx"), "expect": False},
    {"name": "40,000 characters, isomorphic", "args": renamed(40_000, 75), "limit_ms": 500},
    {
        "name": "40,000 characters, the last two collapse",
        "args": collapse_at_the_end(40_000, 76),
        "limit_ms": 500,
    },
]


def brute(s, t):
    # Replace each character by the index of its first appearance: the strings' shapes.
    return [s.index(ch) for ch in s] == [t.index(ch) for ch in t]


def naive(s, t):
    """The O(n²) approach the large tests must reject: compare every pair of positions."""
    n = len(s)
    for i in range(n):
        for j in range(i + 1, n):
            if (s[i] == s[j]) != (t[i] == t[j]):
                return False
    return True


def random_cases(rng: random.Random):
    for _ in range(100):  # unrelated strings over small alphabets
        n = rng.randint(1, 8)
        yield (
            "".join(rng.choice("abc") for _ in range(n)),
            "".join(rng.choice("xyz") for _ in range(n)),
        )
    for _ in range(200):  # a true renaming, sometimes with one character changed
        n = rng.randint(1, 8)
        s = "".join(rng.choice("abcd -") for _ in range(n))
        names = dict(zip("abcd -", rng.sample("pqrs.*", 6), strict=True))
        t = [names[ch] for ch in s]
        if rng.random() < 0.6:
            t[rng.randrange(n)] = rng.choice("pqrs.*")
        yield (s, "".join(t))
