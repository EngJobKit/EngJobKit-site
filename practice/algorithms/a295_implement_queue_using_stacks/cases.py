"""Tests for Implement Queue using Stacks. Expected results come from solution.py, checked
against Brute, a plain list that pops from the front."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["MyQueue"],
            ["push", 8],
            ["push", 3],
            ["peek"],
            ["push", 5],
            ["pop"],
            ["pop"],
            ["empty"],
            ["pop"],
            ["empty"],
        ],
        "expect": [None, None, None, 8, None, 8, 3, False, 5, True],
    },
    {
        "name": "Example 2",
        "ops": [
            ["MyQueue"],
            ["push", 1],
            ["push", 2],
            ["pop"],
            ["push", 3],
            ["push", 4],
            ["pop"],
            ["pop"],
            ["peek"],
        ],
        "expect": [None, None, None, 1, None, None, 2, 3, 4],
    },
]


def random_calls(n: int, seed: float, lo: int = -9, hi: int = 9) -> list:
    """n calls after the constructor, each valid: pop and peek only on a non-empty queue."""
    rng = random.Random(seed)
    ops, size = [["MyQueue"]], 0
    for _ in range(n):
        r = rng.random()
        if r < 0.1:
            ops.append(["empty"])
        elif size and r < 0.55:
            op = rng.choice(["pop", "pop", "peek"])
            ops.append([op])
            size -= op == "pop"
        else:
            ops.append(["push", rng.randint(lo, hi)])
            size += 1
    return ops


def long_queue_turning_over(size: int, rounds: int) -> list:
    """A long queue, then rounds of peek, pop and push, so it stays long. Reaching the front by
    pouring everything onto a second stack and back costs the whole length every time."""
    rng = random.Random(295)
    ops = [["MyQueue"]] + [["push", rng.randint(1, 9)] for _ in range(size)]
    for _ in range(rounds):
        ops += [["peek"], ["pop"], ["push", rng.randint(1, 9)]]
    return ops


def fill_then_drain(n: int) -> list:
    """n pushes, then n pops: pouring back and forth on every pop is O(n^2) in total."""
    rng = random.Random(2950)
    return [["MyQueue"]] + [["push", rng.randint(1, 9)] for _ in range(n)] + [["pop"]] * n


HIDDEN = [
    {"name": "one value", "ops": [["MyQueue"], ["push", 7], ["peek"], ["pop"], ["empty"]]},
    {
        "name": "a new queue is empty",
        "ops": [["MyQueue"], ["empty"], ["push", 0], ["empty"], ["peek"], ["empty"]],
    },
    {
        "name": "peek twice, then pop",
        "ops": [["MyQueue"], ["push", 4], ["push", 9], ["peek"], ["peek"], ["pop"], ["peek"]],
    },
    {
        "name": "pushes while older values wait",
        "ops": [
            ["MyQueue"],
            ["push", 10],
            ["push", 20],
            ["push", 30],
            ["pop"],
            ["push", 40],
            ["push", 50],
            ["pop"],
            ["push", 60],
            ["pop"],
            ["pop"],
            ["pop"],
            ["peek"],
        ],
    },
    {
        "name": "emptied and refilled three times",
        "ops": [
            ["MyQueue"],
            ["push", 1],
            ["pop"],
            ["empty"],
            ["push", 2],
            ["push", 3],
            ["pop"],
            ["pop"],
            ["empty"],
            ["push", 4],
            ["peek"],
            ["pop"],
            ["empty"],
        ],
    },
    {
        "name": "equal values",
        "ops": [
            ["MyQueue"],
            ["push", 6],
            ["push", 6],
            ["push", 6],
            ["pop"],
            ["peek"],
            ["pop"],
            ["pop"],
            ["empty"],
        ],
    },
    {
        "name": "the extremes",
        "ops": [
            ["MyQueue"],
            ["push", 10**9],
            ["push", -(10**9)],
            ["pop"],
            ["peek"],
            ["push", 0],
            ["pop"],
            ["pop"],
            ["empty"],
        ],
    },
    {"name": "300 random calls", "ops": random_calls(300, 1, -(10**9), 10**9)},
    {"name": "2,000 random calls", "ops": random_calls(2_000, 2, -1000, 1000)},
    {
        "name": "a queue of 2,000, turned over 2,000 times",
        "ops": long_queue_turning_over(2_000, 2_000),
        "limit_ms": 100,
    },
    {"name": "5,000 pushes, then 5,000 pops", "ops": fill_then_drain(5_000), "limit_ms": 100},
]


class Brute:
    """Obviously correct, and breaks the rules: a list that pops from the front."""

    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        return self.items.pop(0)

    def peek(self):
        return self.items[0]

    def empty(self):
        return not self.items


class Naive:
    """Stack operations only, but O(n) per call: one stack with the newest value on top, and to
    reach the front, pour everything onto a spare stack and back again."""

    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def _front(self, remove):
        spare = []
        while self.stack:
            spare.append(self.stack.pop())
        front = spare.pop() if remove else spare[-1]
        while spare:
            self.stack.append(spare.pop())
        return front

    def pop(self):
        return self._front(True)

    def peek(self):
        return self._front(False)

    def empty(self):
        return not self.stack


def random_cases(rng: random.Random):
    for _ in range(200):
        yield random_calls(rng.randint(1, 30), rng.random())
