"""Tests for Reverse Nodes in k-Group. The list is written as plain values; the method returns
the new head, read back as a list ("result": "listnode")."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 2, 3, 4, 5, 6, 7], 3), "expect": [3, 2, 1, 6, 5, 4, 7]},
    {"name": "Example 2", "args": ([10, 20, 30, 40], 2), "expect": [20, 10, 40, 30]},
    {"name": "Example 3", "args": ([5, 6, 7], 1), "expect": [5, 6, 7]},
]


def long_list(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]


HIDDEN = [
    {"name": "one node", "args": ([5], 1), "expect": [5]},
    {"name": "two nodes, k = 2", "args": ([1, 2], 2), "expect": [2, 1]},
    {"name": "k equals the length", "args": ([4, 7, 1], 3), "expect": [1, 7, 4]},
    {"name": "k one less than the length", "args": ([1, 2, 3, 4, 5], 4), "expect": [4, 3, 2, 1, 5]},
    {"name": "exact multiple of k", "args": (list(range(1, 10)), 3)},
    {"name": "leftover of k - 1 nodes", "args": (list(range(1, 9)), 3)},
    {"name": "repeated values", "args": ([1, 2, 1, 2, 1, 2], 2), "expect": [2, 1, 2, 1, 2, 1]},
    {"name": "k = 2, odd length", "args": ([9, 8, 7, 6, 5], 2), "expect": [8, 9, 6, 7, 5]},
    {"name": "1,000 nodes, k = 7", "args": (list(range(1000)), 7)},
    {"name": "20,000 nodes, k = 20,000", "args": (long_list(20_000, 1520), 20_000)},
    {"name": "25,000 nodes, k = 2", "args": (long_list(25_000, 152), 2), "limit_ms": 500},
    {"name": "25,001 nodes, k = 3", "args": (long_list(25_001, 153), 3), "limit_ms": 500},
]


def brute(values, k):
    out = []
    full = len(values) - len(values) % k  # the nodes in complete groups
    for start in range(0, full, k):
        out.extend(reversed(values[start : start + k]))
    return out + values[full:]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values, k):
    """The O(n²/k) approach the large tests must reject: before each group, count every node
    left in the list instead of looking only k nodes ahead."""
    dummy = _Node(None)
    for v in reversed(values):
        dummy.next = _Node(v, dummy.next)
    before = dummy
    while True:
        count, node = 0, before.next
        while node:
            count, node = count + 1, node.next
        if count < k:
            break
        first, prev, cur = before.next, None, before.next
        for _ in range(k):
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt
        before.next, first.next = prev, cur
        before = first
    out, node = [], dummy.next
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(1, 11):
        for _ in range(20):
            yield ([rng.randint(0, 9) for _ in range(n)], rng.randint(1, n))
