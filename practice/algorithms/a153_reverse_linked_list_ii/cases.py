"""Tests for Reverse Linked List II. The list is written as plain values; positions are 1-based;
the method returns the new head, read back as a list ("result": "listnode")."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([10, 20, 30, 40, 50, 60], 2, 5),
        "expect": [10, 50, 40, 30, 20, 60],
    },
    {"name": "Example 2", "args": ([3, 1, 4], 1, 3), "expect": [4, 1, 3]},
    {"name": "Example 3", "args": ([8], 1, 1), "expect": [8]},
]


def long_list(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]


HIDDEN = [
    {"name": "left equals right", "args": ([1, 2, 3, 4], 3, 3), "expect": [1, 2, 3, 4]},
    {"name": "two nodes, both", "args": ([1, 2], 1, 2), "expect": [2, 1]},
    {"name": "two nodes, the last only", "args": ([1, 2], 2, 2), "expect": [1, 2]},
    {"name": "a prefix", "args": ([1, 2, 3, 4, 5], 1, 3), "expect": [3, 2, 1, 4, 5]},
    {"name": "a suffix", "args": ([1, 2, 3, 4, 5], 3, 5), "expect": [1, 2, 5, 4, 3]},
    {"name": "the whole list", "args": ([1, 2, 3, 4, 5, 6], 1, 6), "expect": [6, 5, 4, 3, 2, 1]},
    {"name": "an adjacent pair", "args": ([1, 2, 3, 4, 5, 6], 3, 4), "expect": [1, 2, 4, 3, 5, 6]},
    {"name": "negative and repeated values", "args": ([-1, 5, -1, 5, 0], 2, 4)},
    {"name": "1,000 nodes, 100 to 900", "args": (list(range(1000)), 100, 900)},
    {
        "name": "25,000 nodes, all of them",
        "args": (long_list(25_000, 153), 1, 25_000),
        "limit_ms": 500,
    },
    {
        "name": "25,000 nodes, 5,001 to 20,000",
        "args": (long_list(25_000, 154), 5_001, 20_000),
        "limit_ms": 500,
    },
]


def brute(values, left, right):
    return values[: left - 1] + values[left - 1 : right][::-1] + values[right:]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values, left, right):
    """The O(n²) approach the large tests must reject: swap the values at positions i and j,
    moving inwards, and find each of those nodes by walking from the head."""
    head = None
    for v in reversed(values):
        head = _Node(v, head)

    def node_at(position):
        node = head
        for _ in range(position - 1):
            node = node.next
        return node

    i, j = left, right
    while i < j:
        a, b = node_at(i), node_at(j)
        a.val, b.val = b.val, a.val
        i, j = i + 1, j - 1
    out, node = [], head
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(1, 11):
        for _ in range(20):
            left = rng.randint(1, n)
            yield ([rng.randint(-9, 9) for _ in range(n)], left, rng.randint(left, n))
