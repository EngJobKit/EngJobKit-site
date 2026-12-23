"""Tests for Longest Valid Parentheses. Expected outputs come from solution.py, checked against
brute(), which grows every start with a running balance."""

import random

SHOWN = [
    {"name": "Example 1", "args": ("())(())",), "expect": 4},
    {"name": "Example 2", "args": (")(()())(",), "expect": 6},
    {"name": "Example 3", "args": ("()(()",), "expect": 2},
]


def random_string(n: int, seed: int, p_open: float = 0.5) -> str:
    rng = random.Random(seed)
    return "".join("(" if rng.random() < p_open else ")" for _ in range(n))


HIDDEN = [
    {"name": "empty string", "args": ("",), "expect": 0},
    {"name": "one (", "args": ("(",), "expect": 0},
    {"name": "one )", "args": (")",), "expect": 0},
    {"name": "one pair", "args": ("()",), "expect": 2},
    {"name": "a pair the wrong way round", "args": (")(",), "expect": 0},
    {"name": "only closers", "args": (")))",), "expect": 0},
    {"name": "valid pieces side by side join", "args": ("()(())",), "expect": 6},
    {"name": "unmatched ( at the start", "args": ("((()",), "expect": 2},
    {"name": "unmatched ) in the middle", "args": ("())()",), "expect": 2},
    {"name": "longest run at the start", "args": ("((())())(()",), "expect": 8},
    {"name": "longest run in the middle", "args": (")()(()))((",), "expect": 6},
    {"name": "many openers, one pair at the end", "args": ("((((((()",), "expect": 2},
    {"name": "1,000 random characters", "args": (random_string(1000, 32, 0.55),)},
    {
        "name": "20,000 unmatched ( then 5,000 pairs",
        "args": ("(" * 20_000 + "()" * 5_000,),
        "expect": 10_000,
        "limit_ms": 500,
    },
    {
        "name": "15,000 nested pairs",
        "args": ("(" * 15_000 + ")" * 15_000,),
        "expect": 30_000,
        "limit_ms": 500,
    },
]


def brute(s):
    """Every start, extended with a running balance: a balance of 0 ends a valid substring, and a
    negative balance means no longer one can start here. O(n²)."""
    best = 0
    for start in range(len(s)):
        balance = 0
        for end in range(start, len(s)):
            balance += 1 if s[end] == "(" else -1
            if balance < 0:
                break
            if balance == 0:
                best = max(best, end - start + 1)
    return best


def random_cases(rng: random.Random):
    for _ in range(400):
        n = rng.randint(0, 14)
        p = rng.choice([0.4, 0.5, 0.6])
        yield ("".join("(" if rng.random() < p else ")" for _ in range(n)),)
