"""Tests for Is Subsequence. Expected outputs come from solution.py, checked against brute().

The large tests reject the O(len(s) × len(t)) table, not the greedy walk written with built-ins
(t.find from the last match, or `c in iterator`), which is the same O(len(t)) algorithm."""

import random
import string


def planted(n_t: int, n_s: int, seed: int, found: bool) -> tuple[str, str]:
    """t: n_t random letters from a to y. s: n_s letters copied from positions spread evenly
    across t, so s is a subsequence. found=False: s ends in z, which t never has, so the walk
    reads all of t before it can answer."""
    rng = random.Random(seed)
    t = [rng.choice(string.ascii_lowercase[:25]) for _ in range(n_t)]
    step = n_t // n_s
    s = [t[k * step + rng.randrange(step)] for k in range(n_s)]
    if not found:
        s[-1] = "z"
    return "".join(s), "".join(t)


SHOWN = [
    {"name": "Example 1", "args": ("dot", "dragonfruit"), "expect": True},
    {"name": "Example 2", "args": ("fog", "dragonfruit"), "expect": False},
    {"name": "Example 3", "args": ("", "kiwi"), "expect": True},
]

HIDDEN = [
    {"name": "both empty", "args": ("", ""), "expect": True},
    {"name": "t is empty", "args": ("a", ""), "expect": False},
    {"name": "equal strings", "args": ("plum", "plum"), "expect": True},
    {"name": "s is longer than t", "args": ("apples", "apple"), "expect": False},
    {"name": "the right letters in the wrong order", "args": ("ba", "ab"), "expect": False},
    {"name": "a letter needed twice, t has it once", "args": ("aab", "ab"), "expect": False},
    {"name": "a letter needed twice, t has it twice", "args": ("aa", "banana"), "expect": True},
    {"name": "the match ends on t's last letter", "args": ("az", "abcdz"), "expect": True},
    {"name": "the last letter of s is missing", "args": ("acz", "abcabc"), "expect": False},
    {"name": "one letter at the very end", "args": ("z", "aaaaz"), "expect": True},
    {"name": "s is t with one letter dropped", "args": ("lemn", "lemon"), "expect": True},
    {"name": "every letter of s repeated in t", "args": ("abc", "aabbcc"), "expect": True},
    {
        "name": "1,000 letters in 90,000, found",
        "args": planted(90_000, 1000, 111, True),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "1,000 letters in 90,000, the last one missing",
        "args": planted(90_000, 1000, 112, False),
        "expect": False,
        "limit_ms": 500,
    },
]


def brute(s, t):
    """can[i][j]: the first i letters of s are a subsequence of the first j letters of t. The
    O(len(s) × len(t)) table the large tests reject."""
    can = [[i == 0 for _ in range(len(t) + 1)] for i in range(len(s) + 1)]
    for i in range(1, len(s) + 1):
        for j in range(1, len(t) + 1):
            can[i][j] = can[i][j - 1] or (s[i - 1] == t[j - 1] and can[i - 1][j - 1])
    return can[len(s)][len(t)]


def random_cases(rng: random.Random):
    for _ in range(300):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(0, 10)))
        if t and rng.random() < 0.5:  # a real subsequence, possibly with one letter changed
            s = "".join(c for c in t if rng.random() < 0.5)
            if s and rng.random() < 0.4:
                k = rng.randrange(len(s))
                s = s[:k] + rng.choice("abcd") + s[k + 1 :]
        else:  # unrelated
            s = "".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
        yield (s, t)
