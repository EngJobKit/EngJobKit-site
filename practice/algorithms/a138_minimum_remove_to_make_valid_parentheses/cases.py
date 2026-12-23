"""Tests for Minimum Remove to Make Valid Parentheses. Several answers can be right, so
checker.py accepts any valid subsequence of s as long as the reference's answer. brute() tries
every set of removals, smallest first, when s has at most 12 parentheses, and otherwise uses
the two-pass method (unmatched ")" left to right, then extra "(" right to left)."""

import random
from itertools import combinations

SHOWN = [
    {"name": "Example 1", "args": ("ab)c(d)e",), "expect": "abc(d)e"},
    {"name": "Example 2", "args": ("x(y(z)",), "expect": "xy(z)"},
    {"name": "Example 3", "args": (")(",), "expect": ""},
]


def mostly_letters(n: int, seed: int) -> str:
    """Letters with a few balanced pairs inside, and unmatched parentheses at both ends: few
    removals, but almost every character is kept."""
    rng = random.Random(seed)
    middle = []
    while len(middle) < n - 6:
        if rng.random() < 0.02:
            middle += ["(", *rng.choices("abc", k=rng.randint(0, 5)), ")"]
        else:
            middle.append(rng.choice("abcdefghij"))
    return "))(" + "".join(middle) + ")(("


def mostly_closers(n: int, seed: int) -> str:
    """Random characters with three times as many ")" as "(": about a fifth of s has to go."""
    rng = random.Random(seed)
    return "".join(rng.choices("()abcdefgh", weights=[10, 30, 8, 8, 8, 8, 7, 7, 7, 7], k=n))


HIDDEN = [
    {"name": "letters only", "args": ("abc",), "expect": "abc"},
    {"name": "one (", "args": ("(",), "expect": ""},
    {"name": "one )", "args": (")",), "expect": ""},
    {"name": "nothing can be matched", "args": ("))(((",), "expect": ""},
    {"name": "an extra ) at the end", "args": ("(a(b)c)d)",), "expect": "(a(b)c)d"},
    {"name": "one of each, wrong order", "args": ("a)b(c",), "expect": "abc"},
    {"name": "an extra ) between pairs", "args": ("()())()",), "expect": "()()()"},
    {"name": "already valid", "args": ("(((abc)))",), "expect": "(((abc)))"},
    {"name": "unmatched at both ends", "args": (")a(b)c(",), "expect": "a(b)c"},
    {"name": "an extra ( after a letter", "args": ("x((y)z",), "expect": "x(y)z"},
    {"name": "ten ( and one )", "args": ("(" * 10 + ")",), "expect": "()"},
    {"name": "2,000 random characters", "args": (mostly_closers(2000, 1249),)},
    {
        "name": "95,000 characters, mostly letters",
        "args": (mostly_letters(95_000, 12490),),
        "limit_ms": 300,
    },
    {
        "name": "95,000 characters, many unmatched )",
        "args": (mostly_closers(95_000, 124900),),
        "limit_ms": 300,
    },
]


def valid(t: str) -> bool:
    balance = 0
    for c in t:
        balance += (c == "(") - (c == ")")
        if balance < 0:
            return False
    return balance == 0


def two_pass(s: str) -> str:
    """Drop every ")" that closes nothing (left to right), then drop the "(" left over, starting
    from the right."""
    kept, balance = [], 0
    for c in s:
        if c == ")":
            if not balance:
                continue
            balance -= 1
        elif c == "(":
            balance += 1
        kept.append(c)
    out = []
    for c in reversed(kept):
        if c == "(" and balance:
            balance -= 1
            continue
        out.append(c)
    return "".join(reversed(out))


def brute(s):
    """Remove 0, 1, 2, ... parentheses in every possible way, and return the first valid result:
    exponential, so only when s has at most 12 parentheses. Beyond that, the two-pass method."""
    parens = [i for i, c in enumerate(s) if c in "()"]
    if len(parens) > 12:
        return two_pass(s)
    for k in range(len(parens) + 1):
        for removed in combinations(parens, k):
            gone = set(removed)
            t = "".join(c for i, c in enumerate(s) if i not in gone)
            if valid(t):
                return t
    return ""


def naive(s):
    """The two-pass method, building the answer in the backward pass with insert(0, c). Each
    insert shifts the whole list: O(n²) when most characters are kept."""
    kept, balance = [], 0
    for c in s:
        if c == ")":
            if not balance:
                continue
            balance -= 1
        elif c == "(":
            balance += 1
        kept.append(c)
    out: list[str] = []
    for c in reversed(kept):
        if c == "(" and balance:
            balance -= 1
            continue
        out.insert(0, c)
    return "".join(out)


def random_cases(rng: random.Random):
    for _ in range(400):
        n = rng.randint(1, 12)
        alphabet = rng.choice(["()", "()a", "(()ab", "())ab"])
        yield ("".join(rng.choice(alphabet) for _ in range(n)),)
