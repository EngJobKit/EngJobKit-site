"""Tests for Delete the Middle Node of a Linked List. The list is written as plain values; the
method returns the new head, which the test reads back as a list ("result": "listnode" in
problem.json).

There is no time-limited test: counting the nodes and then walking to the middle is O(n) too, so
no limit separates it from the one-pass fast and slow pointers. The large cases check
correctness on long lists instead."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 9, 4, 7, 1],), "expect": [2, 9, 7, 1]},
    {"name": "Example 2", "args": ([6, 3, 8, 5],), "expect": [6, 3, 5]},
    {"name": "Example 3", "args": ([7],), "expect": []},
]

_rng = random.Random(158)
EVEN = [_rng.randint(1, 9) for _ in range(30_000)]
ODD = [_rng.randint(1, 9) for _ in range(30_001)]

HIDDEN = [
    {"name": "two nodes: the second goes", "args": ([4, 9],), "expect": [4]},
    {"name": "three nodes", "args": ([1, 2, 3],), "expect": [1, 3]},
    {"name": "six nodes", "args": ([10, 20, 30, 40, 50, 60],), "expect": [10, 20, 30, 50, 60]},
    {"name": "seven nodes", "args": ([7, 6, 5, 4, 3, 2, 1],), "expect": [7, 6, 5, 3, 2, 1]},
    {"name": "the middle value repeats", "args": ([5, 1, 5, 1, 5],), "expect": [5, 1, 1, 5]},
    {"name": "all values equal", "args": ([8, 8, 8, 8],), "expect": [8, 8, 8]},
    {"name": "large values", "args": ([100_000, 1, 100_000],), "expect": [100_000, 100_000]},
    {"name": "100 nodes", "args": (list(range(1, 101)),)},
    {"name": "101 nodes", "args": (list(range(1, 102)),)},
    {"name": "30,000 nodes", "args": (EVEN,)},
    {"name": "30,001 nodes", "args": (ODD,)},
]


def brute(values):
    mid = len(values) // 2
    return values[:mid] + values[mid + 1 :]


def random_cases(rng: random.Random):
    for n in range(1, 15):
        for _ in range(15):
            yield ([rng.randint(1, 9) for _ in range(n)],)
