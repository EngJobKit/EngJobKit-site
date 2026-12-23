"""Tests for Middle of the Linked List. The list is written as plain values; the method returns
the middle node, which the test reads as the list from that node to the end ("result":
"listnode" in problem.json).

There is no time-limited test: counting the nodes and walking to the middle is O(n) too, so no
limit separates it from the one-pass fast and slow pointers. The large cases check correctness on
long lists instead."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([4, 2, 9, 6, 1],), "expect": [9, 6, 1]},
    {"name": "Example 2", "args": ([8, 3, 5, 7],), "expect": [5, 7]},
    {"name": "Example 3", "args": ([6],), "expect": [6]},
]

_rng = random.Random(161)
EVEN = [_rng.randint(1, 9) for _ in range(20_000)]
ODD = [_rng.randint(1, 9) for _ in range(20_001)]

HIDDEN = [
    {"name": "two nodes", "args": ([1, 2],), "expect": [2]},
    {"name": "three nodes", "args": ([1, 2, 3],), "expect": [2, 3]},
    {"name": "six nodes", "args": ([10, 20, 30, 40, 50, 60],), "expect": [40, 50, 60]},
    {"name": "seven nodes", "args": ([7, 6, 5, 4, 3, 2, 1],), "expect": [4, 3, 2, 1]},
    {
        "name": "the middle value appears earlier",
        "args": ([3, 3, 3, 4, 3],),
        "expect": [3, 4, 3],
    },
    {"name": "all values equal", "args": ([5, 5, 5, 5],), "expect": [5, 5]},
    {"name": "99 nodes", "args": ([i % 100 + 1 for i in range(99)],)},
    {"name": "100 nodes", "args": ([100 - i for i in range(100)],)},
    {"name": "20,000 nodes", "args": (EVEN,)},
    {"name": "20,001 nodes", "args": (ODD,)},
]


def brute(values):
    return values[len(values) // 2 :]


def random_cases(rng: random.Random):
    for n in range(1, 15):
        for _ in range(15):
            yield ([rng.randint(1, 9) for _ in range(n)],)
