"""Tests for String Compression. The method compresses chars in place and returns the new length
k; the test reads chars after the call ("check": "arg0") and checker.py compares its first k
entries with the compressed form ("compare": "validator"), ignoring what follows. Each "expect"
is just the compressed form, which is what the review shows.

The returned k itself can't be checked: with "check": "arg0" the runner compares the argument,
not the return value. With at most 2,000 characters, every approach is fast, and the O(1)-space
requirement can't be measured, so these tests check correctness only."""

import random
import string


def compressed(chars: list[str]) -> list[str]:
    out = []
    i = 0
    while i < len(chars):
        j = i
        while j < len(chars) and chars[j] == chars[i]:
            j += 1
        out.append(chars[i])
        if j - i > 1:
            out.extend(str(j - i))
        i = j
    return out


def case(name: str, text: str) -> dict:
    chars = list(text)
    return {"name": name, "args": (chars,), "expect": compressed(chars)}


def runs(n: int, seed: int) -> str:
    """About n characters in groups of random lengths, 1 to 30."""
    rng = random.Random(seed)
    parts, total = [], 0
    while total < n:
        length = min(rng.choice([1, 1, 2, 3, 9, 10, 11, 30]), n - total)
        parts.append(rng.choice(string.ascii_letters + string.digits + "#@") * length)
        total += length
    return "".join(parts)


SHOWN = [
    {
        "name": "Example 1",
        "args": (["x", "x", "y", "z", "z", "z"],),
        "expect": ["x", "2", "y", "z", "3"],
    },
    {"name": "Example 2", "args": (["q"],), "expect": ["q"]},
    {
        "name": "Example 3",
        "args": (["m"] * 12 + ["n", "n"],),
        "expect": ["m", "1", "2", "n", "2"],
    },
]

HIDDEN = [
    case("two different characters", "ab"),
    case("two equal characters", "aa"),
    case("no repeats", "abcdef"),
    case("every group has two", "aabbcc"),
    case("a group of 9", "c" * 9),
    case("a group of exactly 10", "c" * 10),
    case("a group of 100", "d" * 100),
    case("digits as characters", "111223"),
    case("symbols", "@@##$"),
    case("same character in separate groups", "aabaa"),
    case("case matters", "aAaA"),
    case("long groups around a single", "a" * 12 + "b" + "c" * 105),
    case("2,000 copies of one character", "z" * 2000),
    case("2,000 characters in runs", runs(2000, seed=97)),
]


def brute(chars):
    """The compressed form, built in a new list (checker.py compares it with the first k entries
    of the reference's chars)."""
    return compressed(chars)


def random_cases(rng: random.Random):
    for _ in range(250):
        pieces = []
        for _ in range(rng.randint(1, 5)):
            pieces.append(rng.choice("ab1") * rng.choice([1, 1, 2, 3, 10, 12]))
        yield (list("".join(pieces)),)
