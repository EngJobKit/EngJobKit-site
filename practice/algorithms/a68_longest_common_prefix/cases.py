"""Tests for Longest Common Prefix. Expected outputs come from solution.py, checked against
brute().

Every reasonable approach is O(total characters) or close to it, and the input is at most 200
strings of 200 characters, so no test has a time limit: they check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": (["interview", "internet", "interval"],), "expect": "inter"},
    {"name": "Example 2", "args": (["stack", "queue", "heap"],), "expect": ""},
    {"name": "Example 3", "args": (["prefix", "pre", "prefixes"],), "expect": "pre"},
]


def shared_then_differ(n: int, shared: int, seed: int) -> list[str]:
    """n strings of 200 letters that share their first `shared` letters; the last string is the
    only one that differs at index `shared` (a scan must reach it to see the difference)."""
    rng = random.Random(seed)
    stem = "".join(rng.choice("abc") for _ in range(shared))
    tail = "".join(rng.choice("abc") for _ in range(200 - shared - 1))
    out = [stem + "a" + tail for _ in range(n - 1)]
    out.append(stem + "z" + tail)
    return out


HIDDEN = [
    {"name": "one string", "args": (["solo"],), "expect": "solo"},
    {"name": "one empty string", "args": ([""],), "expect": ""},
    {"name": "an empty string among others", "args": (["abc", "", "abd"],), "expect": ""},
    {"name": "identical strings", "args": (["same", "same", "same"],), "expect": "same"},
    {"name": "the first string is the longest", "args": (["ab", "a"],), "expect": "a"},
    {
        "name": "the shortest string comes last",
        "args": (["abcdef", "abcde", "abc"],),
        "expect": "abc",
    },
    {
        "name": "only the last string differs",
        "args": (["prefix"] * 4 + ["prefab"],),
        "expect": "pref",
    },
    {"name": "differ at the first character", "args": (["abc", "xbc"],), "expect": ""},
    {"name": "one-letter strings", "args": (["a", "a", "b"],), "expect": ""},
    {
        "name": "200 copies of a 200-letter string",
        "args": (["q" * 200] * 200,),
        "expect": "q" * 200,
    },
    {"name": "200 strings sharing 199 letters", "args": (shared_then_differ(200, 199, 68),)},
    {"name": "200 strings sharing 120 letters", "args": (shared_then_differ(200, 120, 69),)},
]


def brute(strs):
    """Try every prefix of strs[0], longest first."""
    first = strs[0]
    for k in range(len(first), -1, -1):
        if all(word[:k] == first[:k] for word in strs):
            return first[:k]


def random_cases(rng: random.Random):
    for _ in range(300):
        stem = "".join(rng.choice("ab") for _ in range(rng.randint(0, 4)))
        strs = [
            stem[: rng.randint(len(stem) - 1, len(stem))]
            + "".join(rng.choice("ab") for _ in range(rng.randint(0, 4)))
            for _ in range(rng.randint(1, 5))
        ]
        yield (strs,)
