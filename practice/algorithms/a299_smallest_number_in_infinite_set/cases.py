"""Tests for Smallest Number in Infinite Set. Expected results come from solution.py, checked
against Brute, which remembers the popped numbers and counts up from 1 past them."""

import random

POP = ["popSmallest"]
NEW = ["SmallestInfiniteSet"]


def back(num: int) -> list:
    return ["addBack", num]


SHOWN = [
    {
        "name": "Example 1",
        "ops": [NEW, POP, POP, POP, POP, back(3), back(1), POP, POP, POP],
        "expect": [None, 1, 2, 3, 4, None, None, 1, 3, 5],
    },
    {
        "name": "Example 2",
        "ops": [NEW, back(7), POP, back(1), back(1), POP, POP],
        "expect": [None, None, 1, None, None, 1, 2],
    },
]


def random_calls(n: int, seed: float) -> list:
    """n calls: pops, and adds of numbers around the ones popped so far, some still in the set
    and some added twice."""
    rng = random.Random(seed)
    ops, popped = [NEW], 0
    for _ in range(n):
        if rng.random() < 0.6:
            ops.append(POP)
            popped += 1
        else:
            ops.append(back(rng.randint(1, popped + 3)))
    return ops


def returns_near_the_top(pops: int, rounds: int) -> list:
    """Many pops, then rounds of: add back a number just below the highest popped, and pop it
    again. Counting up from 1 past the popped numbers walks almost all of them every time."""
    rng = random.Random(299)
    ops = [NEW] + [POP] * pops
    for _ in range(rounds):
        ops += [back(pops - rng.randint(0, 9)), POP]
    return ops


HIDDEN = [
    {"name": "the first pops count up", "ops": [NEW, POP, POP, POP, POP, POP]},
    {
        "name": "adding back a number never popped",
        "ops": [NEW, POP, back(5), back(2), POP, POP, POP],
    },
    {"name": "adding back 1 to a new set", "ops": [NEW, back(1), POP, POP]},
    {
        "name": "added back in falling order, popped in rising order",
        "ops": [NEW] + [POP] * 6 + [back(6), back(4), back(2), POP, POP, POP, POP],
    },
    {
        "name": "the same number added back three times",
        "ops": [NEW, POP, POP, back(2), back(2), back(2), POP, POP, POP],
    },
    {
        "name": "pop it, add it back, again and again",
        "ops": [NEW, POP, back(1), POP, back(1), POP, back(1), POP, POP],
    },
    {
        "name": "the highest popped number added back",
        "ops": [NEW, POP, POP, POP, back(3), POP, POP, back(4), back(1), POP, POP, POP],
    },
    {"name": "large numbers are already in the set", "ops": [NEW, back(100000), POP, POP]},
    {"name": "300 random calls", "ops": random_calls(300, 1)},
    {"name": "6,000 pops", "ops": [NEW] + [POP] * 6_000, "limit_ms": 80},
    {
        "name": "2,500 pops, then 1,800 numbers added back near the top and popped",
        "ops": returns_near_the_top(2_500, 1_800),
        "limit_ms": 80,
    },
]


class Brute:
    """Obviously correct: remember the numbers that are out, and count up from 1 past them."""

    def __init__(self):
        self.out = set()

    def popSmallest(self):
        x = 1
        while x in self.out:
            x += 1
        self.out.add(x)
        return x

    def addBack(self, num):
        self.out.discard(num)


def random_cases(rng: random.Random):
    for _ in range(200):
        yield random_calls(rng.randint(1, 30), rng.random())
