"""Tests for Count Complete Tree Nodes. Trees are written in level order; a complete tree has no
gaps, so its list is just its n values, and the runner builds the TreeNode tree from it.

There is no time-limited test. Counting every node is O(n) against O(log^2 n) for the reference,
but the test has to list every node, so the tree can't grow past about 50,000 nodes (100 KB of
JSON), and a plain walk over 50,000 nodes takes about 2 ms in Python and a fraction of a
millisecond in Java or C++. No limit tells the two apart reliably on a busy machine, so the
large trees check correctness only, and the explanation says the interviewer still expects the
O(log^2 n) algorithm."""

import random


def complete(n, seed=0, high=50_000):
    """The level order of a complete tree with n nodes and random values."""
    rng = random.Random(seed)
    return [rng.randint(0, high) for _ in range(n)]


def small_values(n):
    """A complete tree with n one-digit values, to keep large inputs small."""
    return [i % 10 for i in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([5, 8, 2, 7, 1, 4, 9, 3],), "expect": 8},
    {"name": "Example 2", "args": ([6, 3, 9, 1, 4, 2, 7],), "expect": 7},
    {
        "name": "Example 3",
        "args": ([14, 9, 21, 3, 11, 18, 6, 1, 12, 7, 16, 4],),
        "expect": 12,
    },
]

HIDDEN = [
    {"name": "empty tree", "args": ([],), "expect": 0},
    {"name": "one node", "args": ([0],), "expect": 1},
    {"name": "a root and a left child", "args": ([4, 2],), "expect": 2},
    {"name": "perfect tree, 3 nodes", "args": ([1, 2, 3],), "expect": 3},
    {"name": "all values zero", "args": ([0] * 10,), "expect": 10},
    {"name": "last level one short of full", "args": (complete(14, 1),), "expect": 14},
    {"name": "last level exactly half full", "args": (complete(23, 2),), "expect": 23},
    {"name": "last level just past half", "args": (complete(24, 3),), "expect": 24},
    {"name": "largest values", "args": ([50_000] * 6,), "expect": 6},
    {"name": "16,384 nodes: one node on the last level", "args": (small_values(2**14),)},
    {"name": "32,767 nodes: a perfect tree", "args": (small_values(2**15 - 1),)},
    {"name": "45,000 nodes: last level about three-eighths full", "args": (small_values(45_000),)},
]


def brute(values):
    """Every value in the list is a node."""
    return sum(1 for v in values if v is not None)


def random_cases(rng: random.Random):
    for n in range(0, 70):
        yield ([rng.randint(0, 50_000) for _ in range(n)],)
    for _ in range(130):
        yield ([rng.randint(0, 9) for _ in range(rng.randint(0, 1100))],)
