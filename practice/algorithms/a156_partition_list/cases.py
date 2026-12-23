"""Tests for Partition List. The list is written as plain values; the method returns the new
head, which the test reads back as a list ("result": "listnode" in problem.json)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([5, 1, 8, 3, 6, 2], 4), "expect": [1, 3, 2, 5, 8, 6]},
    {"name": "Example 2", "args": ([4, 7, 4, 1], 4), "expect": [1, 4, 7, 4]},
    {"name": "Example 3", "args": ([2, 3], 9), "expect": [2, 3]},
]

_rng = random.Random(156)
MIXED = [_rng.randint(0, 9) for _ in range(20_000)]
# One large value, then only small ones: an approach that walks to the end of the small group
# for every small node walks further each time.
SMALL_AFTER_ONE_BIG = [9] + [_rng.randint(0, 4) for _ in range(19_999)]

HIDDEN = [
    {"name": "empty list", "args": ([], 0), "expect": []},
    {"name": "one node, below x", "args": ([3], 5), "expect": [3]},
    {"name": "one node, equal to x", "args": ([5], 5), "expect": [5]},
    {"name": "two nodes, swapped", "args": ([8, 1], 5), "expect": [1, 8]},
    {"name": "all values at least x", "args": ([6, 9, 7, 6], 6), "expect": [6, 9, 7, 6]},
    {"name": "already partitioned", "args": ([1, 2, 3, 7, 8, 9], 5), "expect": [1, 2, 3, 7, 8, 9]},
    {"name": "large values first", "args": ([7, 8, 9, 1, 2, 3], 5), "expect": [1, 2, 3, 7, 8, 9]},
    {"name": "alternating", "args": ([9, 1, 8, 2, 7, 3, 6], 5), "expect": [1, 2, 3, 9, 8, 7, 6]},
    {"name": "negative values and x", "args": ([-3, 4, -8, 0, -1, 2], -1)},
    {"name": "many equal to x", "args": ([3, 3, 1, 3, 2, 3], 3), "expect": [1, 2, 3, 3, 3, 3]},
    {"name": "x below every value", "args": ([-100, 100, 0], -200), "expect": [-100, 100, 0]},
    {"name": "x above every value", "args": ([100, -100, 0], 200), "expect": [100, -100, 0]},
    {"name": "100 nodes", "args": ([(i * 37) % 11 for i in range(100)], 5)},
    {"name": "20,000 nodes, x = 5", "args": (MIXED, 5), "limit_ms": 500},
    {
        "name": "20,000 nodes, one large value first",
        "args": (SMALL_AFTER_ONE_BIG, 5),
        "limit_ms": 500,
    },
]


def brute(values, x):
    return [v for v in values if v < x] + [v for v in values if v >= x]


class _Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt


def naive(values, x):
    """The O(n²) in-place approach the large tests reject: move each small node to the end of the
    block of small nodes at the front, finding that spot by walking from the head every time."""
    dummy = tail = _Node(None)
    for v in values:
        tail.next = _Node(v)
        tail = tail.next
    prev = dummy
    while prev.next:
        node = prev.next
        if node.val >= x:
            prev = node
            continue
        spot = dummy  # walk to the last node of the small block
        while spot.next is not node and spot.next.val < x:
            spot = spot.next
        if spot is prev:  # already right after the small block: the block grows by one
            prev = node
            continue
        prev.next = node.next  # unlink, then relink after the small block
        node.next = spot.next
        spot.next = node
    out, node = [], dummy.next
    while node:
        out.append(node.val)
        node = node.next
    return out


def random_cases(rng: random.Random):
    for n in range(11):
        for _ in range(20):
            yield ([rng.randint(-5, 5) for _ in range(n)], rng.randint(-6, 6))
