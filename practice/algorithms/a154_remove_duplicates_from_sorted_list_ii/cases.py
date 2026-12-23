"""Tests for Remove Duplicates from Sorted List II. The sorted list is written as plain values;
the method returns the new head, read back as a list ("result": "listnode")."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 2, 2, 3, 4, 4, 4, 5],), "expect": [1, 3, 5]},
    {"name": "Example 2", "args": ([7, 7, 7, 8, 9],), "expect": [8, 9]},
    {"name": "Example 3", "args": ([2, 2],), "expect": []},
]


def pairs(count: int) -> list[int]:
    """0, 0, 1, 1, 2, 2, ...: every value is duplicated, so every node goes."""
    return [v // 2 for v in range(2 * count)]


def random_runs(n: int, seed: int) -> list[int]:
    """n sorted values in runs of 1 to 3 equal values."""
    rng = random.Random(seed)
    out, v = [], -5000
    while len(out) < n:
        out.extend([v] * min(rng.choice([1, 1, 2, 3]), n - len(out)))
        v += 1
    return out


HIDDEN = [
    {"name": "empty list", "args": ([],), "expect": []},
    {"name": "one node", "args": ([4],), "expect": [4]},
    {"name": "no duplicates", "args": ([1, 2, 3, 4],), "expect": [1, 2, 3, 4]},
    {"name": "all one value", "args": ([6, 6, 6, 6, 6],), "expect": []},
    {"name": "a run at the end", "args": ([1, 2, 3, 3],), "expect": [1, 2]},
    {"name": "runs back to back", "args": ([1, 1, 2, 2, 3, 4, 4],), "expect": [3]},
    {"name": "one survivor between runs", "args": ([5, 5, 6, 7, 7],), "expect": [6]},
    {"name": "negative values", "args": ([-100000, -3, -3, 0, 100000, 100000],)},
    {"name": "every value twice", "args": (pairs(6),), "expect": []},
    {"name": "1,000 nodes", "args": (random_runs(1000, 1540),)},
    {"name": "20,000 nodes, all in pairs", "args": (pairs(10_000),), "limit_ms": 500},
    {"name": "16,000 nodes in random runs", "args": (random_runs(16_000, 154),), "limit_ms": 500},
]


def brute(values):
    return [v for v in values if values.count(v) == 1]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values):
    """The O(n²) approach the large tests must reject: find a value that repeats, then delete
    every node with that value by walking the whole list from the head; repeat."""
    dummy = _Node(None)
    for v in reversed(values):
        dummy.next = _Node(v, dummy.next)
    while True:
        node = dummy.next
        while node and not (node.next and node.next.val == node.val):
            node = node.next
        if node is None:
            break
        val, before = node.val, dummy
        while before.next:
            if before.next.val == val:
                before.next = before.next.next
            else:
                before = before.next
    out, node = [], dummy.next
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(12):
        for _ in range(18):
            yield (sorted(rng.randint(-4, 4) for _ in range(n)),)
