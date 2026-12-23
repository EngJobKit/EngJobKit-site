"""Tests for Sort List. The list is written as plain values; the method returns the new head,
which the test reads back as a list ("result": "listnode" in problem.json). Sorting the values in
a Python list and writing them back also passes: the time limits reject O(n²) sorts, but no test
can see the extra memory."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, -1, 4, 1, 5],), "expect": [-1, 1, 3, 4, 5]},
    {"name": "Example 2", "args": ([2, 2, 1],), "expect": [1, 2, 2]},
    {"name": "Example 3", "args": ([],), "expect": []},
]

_rng = random.Random(157)
RANDOM = [_rng.randint(-99, 99) for _ in range(20_000)]
FEW_DISTINCT = [_rng.randint(0, 9) for _ in range(20_000)]

HIDDEN = [
    {"name": "one node", "args": ([42],), "expect": [42]},
    {"name": "two nodes, in order", "args": ([1, 2],), "expect": [1, 2]},
    {"name": "two nodes, reversed", "args": ([2, 1],), "expect": [1, 2]},
    {"name": "three nodes", "args": ([3, 1, 2],), "expect": [1, 2, 3]},
    {"name": "already sorted", "args": ([1, 2, 3, 4, 5, 6, 7],), "expect": [1, 2, 3, 4, 5, 6, 7]},
    {
        "name": "reverse sorted",
        "args": ([8, 7, 6, 5, 4, 3, 2, 1],),
        "expect": [1, 2, 3, 4, 5, 6, 7, 8],
    },
    {"name": "all equal", "args": ([5, 5, 5, 5],), "expect": [5, 5, 5, 5]},
    {"name": "extreme values", "args": ([100_000, -100_000, 0, 100_000, -100_000],)},
    {"name": "negatives and duplicates", "args": ([-2, 3, -2, 0, 3, -7, 1],)},
    {"name": "1,000 nodes", "args": ([(i * 7919) % 1000 - 500 for i in range(1000)],)},
    {"name": "20,000 nodes", "args": (RANDOM,), "limit_ms": 500},
    {"name": "20,000 nodes, few distinct values", "args": (FEW_DISTINCT,), "limit_ms": 500},
]


def brute(values):
    return sorted(values)


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values):
    """Insertion sort, the O(n²) approach the large tests reject: take nodes one by one and walk
    the sorted part from its start to find where each one goes."""
    head = None
    for v in reversed(values):
        head = _Node(v, head)
    dummy = _Node(None)
    node = head
    while node:
        nxt = node.next
        spot = dummy
        while spot.next and spot.next.val <= node.val:
            spot = spot.next
        node.next, spot.next = spot.next, node
        node = nxt
    out, node = [], dummy.next
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(14):
        for _ in range(15):
            yield ([rng.randint(-9, 9) for _ in range(n)],)
