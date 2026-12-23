"""Tests for Decode String. Expected outputs come from solution.py, checked against brute(),
which expands the innermost group and writes the result back into the string, until no
brackets are left."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("3[ab]c",), "expect": "abababc"},
    {"name": "Example 2", "args": ("2[x3[y]]z",), "expect": "xyyyxyyyz"},
    {"name": "Example 3", "args": ("ab12[c]",), "expect": "ab" + "c" * 12},
]


def siblings(seed: int) -> str:
    """Groups side by side at the top level, with loose letters between them, until the decoded
    string nears 10^5 characters (or s nears 10^4)."""
    rng = random.Random(seed)
    parts: list[str] = []
    length = decoded = 0
    while decoded < 95_000 and length < 9_950:
        if rng.random() < 0.2:
            part = rng.choice("pqrs")
            decoded += 1
        else:
            k, text = rng.randint(2, 99), "".join(rng.choices("abcde", k=rng.randint(1, 3)))
            part = f"{k}[{text}]"
            decoded += k * len(text)
        parts.append(part)
        length += len(part)
    return "".join(parts)


def deep(levels: int, doubled: int, seed: int) -> str:
    """Groups nested `levels` deep, each with a letter before it and sometimes one after it. The
    innermost `doubled` groups have count 2, the rest count 1."""
    rng = random.Random(seed)
    opens = [rng.choice("mno") + ("2[" if i >= levels - doubled else "1[") for i in range(levels)]
    closes = [rng.choice(["]", "]", "]x"]) for _ in range(levels)]
    return "".join(opens) + "end" + "".join(closes)


def doubling(levels: int) -> str:
    """A letter, then a group of count 2, nested `levels` deep: the output doubles at each level."""
    return "".join(f"{chr(ord('a') + i % 26)}2[" for i in range(levels)) + "z" + "]" * levels


HIDDEN = [
    {"name": "one letter, no brackets", "args": ("a",), "expect": "a"},
    {"name": "a count of 1", "args": ("1[z]",), "expect": "z"},
    {"name": "a two-digit count", "args": ("10[a]",), "expect": "a" * 10},
    {"name": "letters on both sides inside a group", "args": ("3[a2[b]c]",), "expect": "abbc" * 3},
    {"name": "three levels of 2", "args": ("2[2[2[q]]]",), "expect": "q" * 8},
    {"name": "letters before and after a group", "args": ("abc3[d]ef",), "expect": "abcdddef"},
    {"name": "groups side by side", "args": ("2[a]3[b]4[c]",), "expect": "aabbbcccc"},
    {"name": "letters between groups", "args": ("x2[y]z2[w]v",), "expect": "xyyzwwv"},
    {"name": "a group after a nested one", "args": ("2[ab3[c]d]e",)},
    {"name": "the largest count, nested", "args": ("300[a300[b]]",)},
    {"name": "about 900 groups side by side", "args": (siblings(394),)},
    {"name": "800 nested groups", "args": (deep(800, 14, 3940),)},
    {"name": "15 nested doublings", "args": (doubling(15),)},
]


def brute(s):
    """Expand the innermost group (the first "]" and the last "[" before it, with its count) and
    write it back into the string, until no brackets are left."""
    while "[" in s:
        close = s.index("]")
        open_ = s.rindex("[", 0, close)
        start = open_
        while start > 0 and s[start - 1].isdigit():
            start -= 1
        s = s[:start] + int(s[start:open_]) * s[open_ + 1 : close] + s[close + 1 :]
    return s


def random_encoding(rng: random.Random, depth: int) -> str:
    parts = []
    for _ in range(rng.randint(1, 3)):
        if depth and rng.random() < 0.5:
            parts.append(f"{rng.randint(1, 12)}[{random_encoding(rng, depth - 1)}]")
        else:
            parts.append("".join(rng.choices("abc", k=rng.randint(1, 3))))
    return "".join(parts)


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (random_encoding(rng, rng.randint(0, 3)),)
