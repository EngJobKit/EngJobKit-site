"""Tests for Min Stack. Expected results come from solution.py, checked against Brute, which
scans the whole stack on every getMin()."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["MinStack"],
            ["push", 4],
            ["push", 7],
            ["push", 1],
            ["getMin"],
            ["pop"],
            ["getMin"],
            ["top"],
        ],
        "expect": [None, None, None, None, 1, None, 4, 7],
    },
    {
        "name": "Example 2",
        "ops": [
            ["MinStack"],
            ["push", 6],
            ["push", 3],
            ["push", 3],
            ["pop"],
            ["getMin"],
            ["pop"],
            ["getMin"],
        ],
        "expect": [None, None, None, None, None, 3, None, 6],
    },
    {
        "name": "Example 3",
        "ops": [["MinStack"], ["push", -5], ["pop"], ["push", 9], ["getMin"], ["top"]],
        "expect": [None, None, None, None, 9, 9],
    },
]


def random_calls(n: int, seed: float, lo: int = -9, hi: int = 9) -> list:
    """n calls after the constructor, each valid: pop, top and getMin only on a non-empty
    stack. Pushes are a bit more likely, so the stack grows and shrinks."""
    rng = random.Random(seed)
    ops, size = [["MinStack"]], 0
    for _ in range(n):
        if size and rng.random() < 0.55:
            op = rng.choice(["pop", "top", "getMin"])
            ops.append([op])
            size -= op == "pop"
        else:
            ops.append(["push", rng.randint(lo, hi)])
            size += 1
    return ops


def deep_then_queries(pushes: int, queries: int) -> list:
    """A deep stack with its minimum at the bottom, then many getMin() calls: scanning on every
    getMin() costs the full depth each time."""
    rng = random.Random(294)
    ops = [["MinStack"], ["push", 1]]
    ops += [["push", rng.randint(2, 9)] for _ in range(pushes - 1)]
    return ops + [["getMin"]] * queries


HIDDEN = [
    {"name": "one value", "ops": [["MinStack"], ["push", 42], ["top"], ["getMin"]]},
    {
        "name": "the 32-bit extremes",
        "ops": [
            ["MinStack"],
            ["push", 2**31 - 1],
            ["getMin"],
            ["push", -(2**31)],
            ["getMin"],
            ["top"],
            ["pop"],
            ["getMin"],
            ["top"],
        ],
    },
    {
        "name": "rising values: the first stays the minimum",
        "ops": [
            ["MinStack"],
            ["push", -3],
            ["push", 0],
            ["push", 8],
            ["push", 15],
            ["getMin"],
            ["pop"],
            ["pop"],
            ["getMin"],
            ["top"],
        ],
    },
    {
        "name": "falling values: each pop brings back the one below",
        "ops": [
            ["MinStack"],
            ["push", 9],
            ["push", 5],
            ["push", 2],
            ["push", -4],
            ["getMin"],
            ["pop"],
            ["getMin"],
            ["pop"],
            ["getMin"],
            ["pop"],
            ["getMin"],
        ],
    },
    {
        "name": "all equal",
        "ops": [
            ["MinStack"],
            ["push", 7],
            ["push", 7],
            ["push", 7],
            ["pop"],
            ["getMin"],
            ["pop"],
            ["top"],
            ["getMin"],
        ],
    },
    {
        "name": "the minimum repeated lower down",
        "ops": [
            ["MinStack"],
            ["push", 2],
            ["push", 8],
            ["push", 2],
            ["push", 5],
            ["getMin"],
            ["pop"],
            ["pop"],
            ["getMin"],
            ["pop"],
            ["getMin"],
            ["top"],
        ],
    },
    {
        "name": "emptied and refilled three times",
        "ops": [
            ["MinStack"],
            ["push", 3],
            ["getMin"],
            ["pop"],
            ["push", 10],
            ["push", 1],
            ["getMin"],
            ["pop"],
            ["pop"],
            ["push", 4],
            ["getMin"],
            ["top"],
            ["pop"],
            ["push", 12],
            ["getMin"],
        ],
    },
    {
        "name": "zero and negatives",
        "ops": [
            ["MinStack"],
            ["push", 0],
            ["push", -1],
            ["push", -1],
            ["getMin"],
            ["pop"],
            ["getMin"],
            ["pop"],
            ["getMin"],
            ["top"],
        ],
    },
    {"name": "300 random calls", "ops": random_calls(300, 1, -(2**31), 2**31 - 1)},
    {"name": "2,000 random calls", "ops": random_calls(2_000, 2, -1000, 1000)},
    {
        "name": "4,800 values, then 4,800 getMin calls",
        "ops": deep_then_queries(4_800, 4_800),
        "limit_ms": 80,
    },
]


class Brute:
    """Obviously correct: a plain list, scanned on every getMin()."""

    def __init__(self):
        self.items = []

    def push(self, val):
        self.items.append(val)

    def pop(self):
        self.items.pop()

    def top(self):
        return self.items[-1]

    def getMin(self):
        return min(self.items)


def random_cases(rng: random.Random):
    for _ in range(200):
        yield random_calls(rng.randint(1, 30), rng.random())
