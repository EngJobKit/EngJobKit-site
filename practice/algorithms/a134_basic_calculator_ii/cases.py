"""Tests for Basic Calculator II. Expected outputs come from solution.py, checked against
brute(), which evaluates by the grammar: split at the last + or -, then at the last * or /."""

import random
import re

SHOWN = [
    {"name": "Example 1", "args": ("2 + 3 * 4",), "expect": 14},
    {"name": "Example 2", "args": (" 20 / 3 - 1 ",), "expect": 5},
    {"name": "Example 3", "args": ("8 - 9 / 2 * 3",), "expect": -4},
]


def chain(rng: random.Random, value: int, target_len: int, cap: int) -> tuple[str, int]:
    """A run of * and / steps starting from value, about target_len characters long. It divides
    when the value passes cap and multiplies when it gets small, so it stays between 1 and
    9 * cap. Returns the text and the final value."""
    parts = [str(value)]
    size = len(parts[0])
    while size < target_len:
        k = rng.randint(2, 9)
        if value > cap or (value >= 10 and rng.random() < 0.4):
            parts.append(f"/{k}")
            value //= k
        else:
            parts.append(f"*{k}")
            value *= k
        size += 2
    return "".join(parts), value


def one_chain(target_len: int, seed: int) -> str:
    """One long term: every operator is * or /, so every step changes the term."""
    rng = random.Random(seed)
    return chain(rng, rng.randint(1, 9), target_len, 10**6)[0]


def many_chains(target_len: int, seed: int) -> str:
    """Terms of 5 to 15 steps of * and /, joined by + and -."""
    rng = random.Random(seed)
    parts: list[str] = []
    size = 0
    while size < target_len:
        if parts:
            parts.append(rng.choice("+-"))
        text, _ = chain(rng, rng.randint(1, 99), rng.randint(5, 15) * 2, 10**4)
        parts.append(text)
        size += len(text) + 1
    return "".join(parts)


HIDDEN = [
    {"name": "one number", "args": ("42",), "expect": 42},
    {"name": "zero", "args": ("0",), "expect": 0},
    {"name": "the largest int, with spaces around it", "args": ("  2147483647  ",)},
    {"name": "negative term divided", "args": ("1 - 7 / 2",), "expect": -2},
    {"name": "a fraction of a subtracted term drops to 0", "args": ("5 - 6 / 7",), "expect": 5},
    {"name": "division then multiplication", "args": ("14 / 3 * 3",), "expect": 12},
    {"name": "multiplication then division", "args": ("3 * 4 / 5",), "expect": 2},
    {"name": "two divisions, left to right", "args": ("100 / 7 / 2",), "expect": 7},
    {"name": "minus is left-associative", "args": ("2 - 3 - 4",), "expect": -5},
    {"name": "every operator", "args": ("1+2*3-4/2+5*6/4",), "expect": 12},
    {"name": "large product before a division", "args": ("1000000 * 2000 / 1000",)},
    {"name": "thirty 2s multiplied", "args": ("*".join(["2"] * 30),), "expect": 2**30},
    {"name": "multiply by zero, subtract the rest", "args": ("0 * 99 - 8 / 3 * 2 + 1",)},
    {
        "name": "95,000 characters in one chain of * and /",
        "args": (one_chain(95_000, 227),),
        "limit_ms": 300,
    },
    {
        "name": "95,000 characters of chains joined by + and -",
        "args": (many_chains(95_000, 2270),),
        "limit_ms": 300,
    },
]


def truncate(a: int, b: int) -> int:
    """a / b rounded toward zero."""
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q


def brute(s):
    """Evaluate by the grammar: an expression is split at its last + or -, and a term at its last
    * or /, because operators of one level apply left to right. Quadratic, which is fine for small
    tests."""
    tokens = re.findall(r"\d+|[-+*/]", s)

    def term(lo: int, hi: int) -> int:
        for i in range(hi - 2, lo, -2):
            if tokens[i] in "*/":
                left, right = term(lo, i), int(tokens[i + 1])
                return left * right if tokens[i] == "*" else truncate(left, right)
        return int(tokens[lo])

    def expression(hi: int) -> int:
        for i in range(hi - 2, 0, -2):
            if tokens[i] in "+-":
                left, right = expression(i), term(i + 1, hi)
                return left + right if tokens[i] == "+" else left - right
        return term(0, hi)

    return expression(len(tokens))


def naive(s):
    """A common first attempt: split into tokens, then do every * and / in place, replacing
    "a * b" with its value. Each replacement shifts the rest of the list: O(n²) at worst."""
    tokens = re.findall(r"\d+|[-+*/]", s)
    i = 1
    while i < len(tokens):
        if tokens[i] in "*/":
            a, b = int(tokens[i - 1]), int(tokens[i + 1])
            tokens[i - 1 : i + 2] = [str(a * b if tokens[i] == "*" else a // b)]
        else:
            i += 2
    total = int(tokens[0])
    for j in range(1, len(tokens), 2):
        total += int(tokens[j + 1]) if tokens[j] == "+" else -int(tokens[j + 1])
    return total


def random_cases(rng: random.Random):
    for _ in range(300):
        parts = [str(rng.randint(0, 12))]
        for _ in range(rng.randint(0, 6)):
            op = rng.choice("+-*/")
            parts += [op, str(rng.randint(1 if op == "/" else 0, 12))]
        yield ("".join(p + rng.choice(["", "", " ", "  "]) for p in parts),)
