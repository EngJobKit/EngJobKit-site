"""Tests for Generate Parentheses. The answer is a list of strings in any order ("compare":
"unordered" in problem.json).

There are only ten possible inputs, and the answer for n = 9 already has 4,862 strings, so no
time limit can separate the backtracking solution from brute(), which tries all 4^n strings
(about 50 ms at n = 9). The tests check correctness only; the explanation says so."""

from itertools import product

SHOWN = [
    {"name": "Example 1", "args": (2,), "expect": ["(())", "()()"]},
    {
        "name": "Example 2",
        "args": (4,),
        "expect": [
            "(((())))",
            "((()()))",
            "((())())",
            "((()))()",
            "(()(()))",
            "(()()())",
            "(()())()",
            "(())(())",
            "(())()()",
            "()((()))",
            "()(()())",
            "()(())()",
            "()()(())",
            "()()()()",
        ],
    },
]

HIDDEN = [
    {"name": "no pairs: one empty string", "args": (0,), "expect": [""]},
    {"name": "one pair", "args": (1,), "expect": ["()"]},
    {
        "name": "three pairs",
        "args": (3,),
        "expect": ["((()))", "(()())", "(())()", "()(())", "()()()"],
    },
    {"name": "five pairs: 42 strings", "args": (5,)},
    {"name": "six pairs: 132 strings", "args": (6,)},
    {"name": "seven pairs: 429 strings", "args": (7,)},
    {"name": "eight pairs: 1,430 strings", "args": (8,)},
    {"name": "nine pairs: 4,862 strings", "args": (9,)},
]


def brute(n):
    """Every string of 2n parentheses, keeping the balanced ones: O(n · 4^n)."""
    out = []
    for chars in product("()", repeat=2 * n):
        balance = 0
        for c in chars:
            balance += 1 if c == "(" else -1
            if balance < 0:  # a ")" with nothing open
                break
        if balance == 0:
            out.append("".join(chars))
    return out
