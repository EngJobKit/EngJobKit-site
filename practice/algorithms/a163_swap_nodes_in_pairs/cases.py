"""Tests for Swap Nodes in Pairs. The list is written as plain values; the method returns the new
head, which the test reads back as a list ("result": "listnode" in problem.json).

There is no time-limited test: every reasonable approach is O(n). The longest lists have 1,000
nodes, so a recursive solution (one call per pair) stays well inside Java's and C++'s stack in the
browser."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([5, 6, 7, 8],), "expect": [6, 5, 8, 7]},
    {"name": "Example 2", "args": ([1, 2, 3],), "expect": [2, 1, 3]},
    {"name": "Example 3", "args": ([],), "expect": []},
]

_rng = random.Random(163)

HIDDEN = [
    {"name": "one node", "args": ([9],), "expect": [9]},
    {"name": "two nodes", "args": ([1, 2],), "expect": [2, 1]},
    {"name": "five nodes", "args": ([1, 2, 3, 4, 5],), "expect": [2, 1, 4, 3, 5]},
    {"name": "six nodes", "args": ([10, 20, 30, 40, 50, 60],), "expect": [20, 10, 40, 30, 60, 50]},
    {"name": "equal values in each pair", "args": ([4, 4, 1, 1],), "expect": [4, 4, 1, 1]},
    {"name": "descending", "args": ([7, 6, 5, 4, 3, 2, 1],), "expect": [6, 7, 4, 5, 2, 3, 1]},
    {
        "name": "zeros and the largest value",
        "args": ([0, 100, 0, 100],),
        "expect": [100, 0, 100, 0],
    },
    {"name": "100 nodes", "args": (list(range(100)),)},
    {"name": "101 nodes", "args": (list(range(101)),)},
    {"name": "999 nodes", "args": ([_rng.randint(0, 100) for _ in range(999)],)},
    {"name": "1,000 nodes", "args": ([_rng.randint(0, 100) for _ in range(1000)],)},
]


def brute(values):
    out = list(values)
    for i in range(0, len(out) - 1, 2):
        out[i], out[i + 1] = out[i + 1], out[i]
    return out


def random_cases(rng: random.Random):
    for n in range(14):
        for _ in range(15):
            yield ([rng.randint(0, 9) for _ in range(n)],)
