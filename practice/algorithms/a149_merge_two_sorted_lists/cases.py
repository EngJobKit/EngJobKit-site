"""Tests for Merge Two Sorted Lists. Both lists are written as plain values; the method returns
the merged list's head, which the test reads back as a list ("result": "listnode")."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([2, 5, 9], [1, 5, 6, 10]),
        "expect": [1, 2, 5, 5, 6, 9, 10],
    },
    {"name": "Example 2", "args": ([], [3, 4]), "expect": [3, 4]},
    {"name": "Example 3", "args": ([], []), "expect": []},
]


def sorted_values(n: int, lo: int, hi: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return sorted(rng.randint(lo, hi) for _ in range(n))


HIDDEN = [
    {"name": "second list empty", "args": ([1, 2, 3], []), "expect": [1, 2, 3]},
    {"name": "one node each", "args": ([8], [-3]), "expect": [-3, 8]},
    {"name": "all of list1 first", "args": ([1, 2, 3], [7, 8, 9]), "expect": [1, 2, 3, 7, 8, 9]},
    {"name": "all of list2 first", "args": ([7, 8, 9], [1, 2]), "expect": [1, 2, 7, 8, 9]},
    {"name": "perfectly alternating", "args": ([1, 3, 5, 7], [2, 4, 6, 8])},
    {"name": "every value equal", "args": ([4, 4, 4], [4, 4]), "expect": [4, 4, 4, 4, 4]},
    {"name": "negative values", "args": ([-10000, -50, 0], [-51, -50, 10000])},
    {"name": "one long, one short", "args": (list(range(0, 60, 2)), [31])},
    {"name": "duplicates across both", "args": ([1, 1, 2, 3, 3], [1, 2, 2, 3])},
    {
        "name": "two lists of 12,000 nodes",
        "args": (sorted_values(12_000, 0, 9, 149), sorted_values(12_000, 0, 9, 1490)),
        "limit_ms": 500,
    },
    {
        "name": "20,000 nodes, all of list1 smaller",
        "args": (sorted_values(20_000, 0, 4, 150), sorted_values(20_000, 5, 9, 151)),
        "limit_ms": 500,
    },
]


def brute(list1, list2):
    return sorted(list1 + list2)


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(list1, list2):
    """The O(n·m) approach the large tests must reject: insert each node of list2 into list1,
    walking from the head every time to find its place."""
    dummy = _Node(None)
    for v in reversed(list1):
        dummy.next = _Node(v, dummy.next)
    for v in list2:
        before = dummy
        while before.next and before.next.val <= v:
            before = before.next
        before.next = _Node(v, before.next)
    out, node = [], dummy.next
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for _ in range(200):
        a = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 6)))
        b = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 6)))
        yield (a, b)
