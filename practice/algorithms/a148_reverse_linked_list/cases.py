"""Tests for Reverse Linked List. The list is written as plain values; the method returns the new
head, which the test reads back as a list ("result": "listnode" in problem.json)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 8, 1, 6],), "expect": [6, 1, 8, 3]},
    {"name": "Example 2", "args": ([4, 9],), "expect": [9, 4]},
    {"name": "Example 3", "args": ([],), "expect": []},
]

HIDDEN = [
    {"name": "one node", "args": ([7],), "expect": [7]},
    {"name": "two equal values", "args": ([5, 5],), "expect": [5, 5]},
    {"name": "three nodes", "args": ([1, 2, 3],), "expect": [3, 2, 1]},
    {"name": "negative values", "args": ([-5000, 0, 5000, -1],), "expect": [-1, 5000, 0, -5000]},
    {"name": "a palindrome", "args": ([2, 4, 6, 4, 2],), "expect": [2, 4, 6, 4, 2]},
    {"name": "ascending", "args": (list(range(1, 11)),), "expect": list(range(10, 0, -1))},
    {"name": "repeated values", "args": ([1, 1, 2, 2, 3],), "expect": [3, 2, 2, 1, 1]},
    {"name": "1,000 nodes", "args": ([(i * 37) % 101 - 50 for i in range(1000)],)},
    {
        "name": "25,000 nodes",
        "args": ([rng.randint(0, 9) for rng in [random.Random(148)] for _ in range(25_000)],),
        "limit_ms": 500,
    },
    {"name": "30,000 nodes", "args": ([i % 10 for i in range(30_000)],), "limit_ms": 500},
]


def brute(values):
    return values[::-1]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values):
    """The O(n²) approach the large tests must reject: repeatedly walk to the last node of what
    is left, detach it and append it to the reversed list."""
    head = None
    for v in reversed(values):
        head = _Node(v, head)
    dummy = tail = _Node(None)
    while head:
        if head.next is None:  # one node left: it goes last
            tail.next, head = head, None
            break
        before = head
        while before.next.next:  # walk to the second-to-last node
            before = before.next
        tail.next, before.next = before.next, None
        tail = tail.next
    out, node = [], dummy.next
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(12):
        for _ in range(15):
            yield ([rng.randint(-9, 9) for _ in range(n)],)
