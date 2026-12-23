"""Tests for Maximum Frequency Stack.

The time-limited test pushes 2,000 copies of one value, then 2,000 different values on top, then
pops 2,000 times. Every pop takes a copy of the buried value, which stays the most frequent
throughout. Naive keeps the stack as a list with a frequency count and, for each pop, scans down
from the top for a value with the highest count: 2,000 steps past the values on top every time,
4 million in all. A heap of (frequency, push order) entries, O(log n) per call, passes."""

import random
from collections import Counter


def mixed_calls(n, seed, values, pops=0.4):
    """n random calls with values from `values`: pop (when the stack isn't empty) with
    probability `pops`, otherwise push."""
    rng = random.Random(seed)
    ops, size = [["FreqStack"]], 0
    for _ in range(n):
        if size and rng.random() < pops:
            ops.append(["pop"])
            size -= 1
        else:
            ops.append(["push", rng.choice(values)])
            size += 1
    return ops


def buried(seed, copies, others):
    """`copies` copies of 0, then `others` distinct values above them, then `copies` pops."""
    rng = random.Random(seed)
    ops = [["FreqStack"]] + [["push", 0]] * copies
    ops += [["push", v] for v in rng.sample(range(1, 10_000), others)]
    return ops + [["pop"]] * copies


def push_all_pop_all(values):
    return [["FreqStack"]] + [["push", v] for v in values] + [["pop"]] * len(values)


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["FreqStack"],
            ["push", 4],
            ["push", 9],
            ["push", 4],
            ["push", 6],
            ["push", 9],
            ["push", 4],
            ["pop"],
            ["pop"],
            ["pop"],
            ["pop"],
        ],
        "expect": [None, None, None, None, None, None, None, 4, 9, 4, 6],
    },
    {
        "name": "Example 2",
        "ops": [
            ["FreqStack"],
            ["push", 5],
            ["push", 5],
            ["pop"],
            ["push", 7],
            ["pop"],
            ["pop"],
        ],
        "expect": [None, None, None, 5, None, 7, 5],
    },
]

HIDDEN = [
    {
        "name": "one value",
        "ops": [["FreqStack"], ["push", 3], ["pop"]],
        "expect": [None, None, 3],
    },
    {
        "name": "all different: an ordinary stack",
        "ops": push_all_pop_all([8, 1, 6, 3]),
        "expect": [None] * 5 + [3, 6, 1, 8],
    },
    {
        "name": "all the same",
        "ops": push_all_pop_all([2, 2, 2, 2]),
        "expect": [None] * 5 + [2, 2, 2, 2],
    },
    {
        "name": "a tie goes to the most recent",
        "ops": push_all_pop_all([1, 2, 1, 2]),
        "expect": [None] * 5 + [2, 1, 2, 1],
    },
    {
        "name": "the most frequent value is at the bottom",
        "ops": push_all_pop_all([9, 9, 9, 1, 2, 3]),
        "expect": [None] * 7 + [9, 9, 3, 2, 1, 9],
    },
    {
        "name": "emptied and refilled",
        "ops": [
            ["FreqStack"],
            ["push", 4],
            ["push", 4],
            ["pop"],
            ["pop"],
            ["push", 6],
            ["push", 4],
            ["pop"],
            ["push", 6],
            ["pop"],
            ["pop"],
        ],
        "expect": [None, None, None, 4, 4, None, None, 4, None, 6, 6],
    },
    {
        "name": "values 0 and 1,000,000,000",
        "ops": push_all_pop_all([0, 1_000_000_000, 0, 1_000_000_000, 1_000_000_000]),
        "expect": [None] * 6 + [1_000_000_000, 1_000_000_000, 0, 1_000_000_000, 0],
    },
    {
        "name": "a staircase of frequencies",
        "ops": push_all_pop_all([v for k in range(1, 7) for v in range(k, 7)]),
    },
    {"name": "300 random calls, 3 values", "ops": mixed_calls(300, 1, [0, 1, 2])},
    {"name": "2,000 random calls, 10 values", "ops": mixed_calls(2000, 2, list(range(10)), 0.45)},
    {"name": "1,000 random calls, many values", "ops": mixed_calls(1000, 3, list(range(200)))},
    {
        "name": "2,000 copies buried under 2,000 other values",
        "ops": buried(4, 2000, 2000),
        "limit_ms": 100,
    },
]


def random_cases(rng: random.Random):
    for _ in range(200):
        values = list(range(rng.choice((1, 2, 3, 5))))
        yield mixed_calls(rng.randint(1, 30), rng.random(), values, rng.choice((0.2, 0.4, 0.6)))


class Brute:
    """The stack as a list. A pop counts every value, then takes the value closest to the top
    that has the highest count."""

    def __init__(self):
        self.stack = []

    def push(self, val):
        self.stack.append(val)

    def pop(self):
        counts = Counter(self.stack)
        top = max(counts.values())
        for i in range(len(self.stack) - 1, -1, -1):
            if counts[self.stack[i]] == top:
                return self.stack.pop(i)


class Naive:
    """The stack as a list with the counts kept up to date. A pop looks up the highest count,
    then scans down from the top for a value that has it."""

    def __init__(self):
        self.stack = []
        self.freq = Counter()

    def push(self, val):
        self.stack.append(val)
        self.freq[val] += 1

    def pop(self):
        top = max(self.freq.values())
        for i in range(len(self.stack) - 1, -1, -1):
            if self.freq[self.stack[i]] == top:
                val = self.stack.pop(i)
                self.freq[val] -= 1
                return val
