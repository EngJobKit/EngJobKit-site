"""Tests for Odd Even Linked List. The list is written as plain values; the method returns the
head, which the test reads back as a list ("result": "listnode" in problem.json)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([10, 20, 30, 40, 50],), "expect": [10, 30, 50, 20, 40]},
    {"name": "Example 2", "args": ([4, 8, 1, 6, 2, 7],), "expect": [4, 1, 2, 8, 6, 7]},
    {"name": "Example 3", "args": ([9, 3],), "expect": [9, 3]},
]

_rng = random.Random(159)
EVEN_LENGTH = [_rng.randint(0, 9) for _ in range(20_000)]
ODD_LENGTH = [_rng.randint(0, 9) for _ in range(20_001)]

HIDDEN = [
    {"name": "empty list", "args": ([],), "expect": []},
    {"name": "one node", "args": ([5],), "expect": [5]},
    {"name": "three nodes", "args": ([1, 2, 3],), "expect": [1, 3, 2]},
    {"name": "four nodes", "args": ([1, 2, 3, 4],), "expect": [1, 3, 2, 4]},
    {
        "name": "values with the opposite parity",
        "args": ([2, 1, 4, 3, 6, 5],),
        "expect": [2, 4, 6, 1, 3, 5],
    },
    {
        "name": "negative and extreme values",
        "args": ([-1_000_000, 1_000_000, 0, -5, 7],),
        "expect": [-1_000_000, 0, 7, 1_000_000, -5],
    },
    {"name": "all values equal", "args": ([3, 3, 3, 3, 3],), "expect": [3, 3, 3, 3, 3]},
    {"name": "100 nodes", "args": (list(range(1, 101)),)},
    {"name": "101 nodes", "args": (list(range(101, 0, -1)),)},
    {"name": "20,000 nodes", "args": (EVEN_LENGTH,), "limit_ms": 500},
    {"name": "20,001 nodes", "args": (ODD_LENGTH,), "limit_ms": 500},
]


def brute(values):
    return values[0::2] + values[1::2]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values):
    """The O(n²) approach the large tests reject: move each even-position node to the end of the
    list, walking to the tail every time instead of keeping a pointer to it."""
    head = None
    for v in reversed(values):
        head = _Node(v, head)
    cur = head
    for _ in range(len(values) // 2):
        moved = cur.next  # the even node after the current odd one
        cur.next = moved.next
        tail = cur
        while tail.next:
            tail = tail.next
        tail.next, moved.next = moved, None
        cur = cur.next
    out, node = [], head
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(14):
        for _ in range(15):
            yield ([rng.randint(-9, 9) for _ in range(n)],)
