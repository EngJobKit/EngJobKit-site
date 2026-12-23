"""Tests for Minimum Absolute Difference in BST. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree before calling getMinimumDifference.

The time-limited test is a balanced BST of 8,191 nodes. Comparing every pair of values (naive()
below, written with itertools.combinations so the pairs come from C) is about 33 million pairs
(about 2 s); the in-order walk visits each node once (a few ms). Collecting the values and
sorting them is O(n log n) and passes, as it should: the explanation covers why the in-order walk
is still the answer an interviewer wants."""

import itertools
import random
from collections import deque

# Test trees are built as nested [value, left, right] lists, then written in level order.


def level_order(root):
    """Nested [value, left, right] lists to level order, with None for a missing child and the
    trailing Nones removed: the notation the tests use."""
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node[0])
        queue.append(node[1])
        queue.append(node[2])
    while out and out[-1] is None:
        out.pop()
    return out


def balanced(sorted_values):
    """A height-balanced BST: the middle value at the root, each half built the same way."""

    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        return [sorted_values[mid], build(lo, mid - 1), build(mid + 1, hi)]

    return level_order(build(0, len(sorted_values) - 1))


def inserted(values):
    """The BST you get by inserting the values one by one, in the given order."""
    root = None
    for v in values:
        if root is None:
            root = [v, None, None]
            continue
        node = root
        while True:
            side = 1 if v < node[0] else 2
            if node[side] is None:
                node[side] = [v, None, None]
                break
            node = node[side]
    return level_order(root)


def random_bst(rng, n, high=100_000):
    return inserted(rng.sample(range(high + 1), n))


SHOWN = [
    {"name": "Example 1", "args": ([10, 5, 16, 2, 7, None, 20],), "expect": 2},
    {"name": "Example 2", "args": ([50, 30, 80, None, 45, 60],), "expect": 5},
    {"name": "Example 3", "args": ([1, None, 100_000],), "expect": 99_999},
]

HIDDEN = [
    {"name": "two nodes, left child", "args": ([1, 0],), "expect": 1},
    {"name": "a value of 0", "args": ([4, 0, 9],), "expect": 4},
    {
        "name": "closest: the root and the largest value on its left",
        "args": ([40, 20, 70, 10, 39, 50, 90],),
        "expect": 1,
    },
    {
        "name": "closest: the root and the smallest value on its right",
        "args": ([40, 20, 70, 10, 30, 41, 90],),
        "expect": 1,
    },
    {"name": "only left children", "args": (inserted([90, 70, 55, 44, 40]),), "expect": 4},
    {"name": "only right children", "args": (inserted([3, 10, 30, 31, 60]),), "expect": 1},
    {
        "name": "closest pair at the bottom",
        "args": (balanced([0, 100, 200, 300, 400, 500, 600, 700, 701, 900]),),
        "expect": 1,
    },
    {"name": "all differences equal", "args": (balanced(list(range(0, 3100, 100))),)},
    {"name": "1,000 levels", "args": (inserted(range(5, 100_000, 97)[:1000]),)},
    {
        "name": "5,000 nodes, random insertion order",
        "args": (random_bst(random.Random(184), 5000),),
    },
    {
        "name": "8,191 nodes, balanced",
        "args": (balanced(sorted(random.Random(1840).sample(range(100_001), 2**13 - 1))),),
        "limit_ms": 500,
    },
]


def brute(values):
    """The closest pair of distinct numbers is always adjacent once they are sorted."""
    vals = sorted(v for v in values if v is not None)
    return min(b - a for a, b in itertools.pairwise(vals))


def naive(values):
    """Every pair of values: O(n^2)."""
    vals = [v for v in values if v is not None]
    return min(abs(a - b) for a, b in itertools.combinations(vals, 2))


def random_cases(rng: random.Random):
    for n in range(2, 20):
        for _ in range(8):
            yield (random_bst(rng, n, rng.choice([30, 1000, 100_000])),)
    for _ in range(40):
        yield (random_bst(rng, rng.randint(20, 200)),)
    for _ in range(16):
        yield (balanced(sorted(rng.sample(range(100_001), rng.randint(2, 100)))),)
