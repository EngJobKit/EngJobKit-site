"""Tests for Search in a Binary Search Tree. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree, calls searchBST and writes the returned
subtree back in level order ([] for None).

A full traversal that ignores the ordering (brute() below) is O(n), and the runner spends O(n)
anyway building the tree and writing the answer back, so no time limit can tell it from the O(h)
search: the large trees check correctness at scale (and walks 1,000 levels deep)."""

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


def parse(values):
    """Level order back to nested [value, left, right] lists (None for an empty tree)."""
    if not values or values[0] is None:
        return None
    root = [values[0], None, None]
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in (1, 2):
            if i < len(values) and values[i] is not None:
                node[side] = [values[i], None, None]
                queue.append(node[side])
            i += 1
    return root


def bst(values):
    """Insert distinct values in the given order into an empty BST; return its level order.
    Sorted input gives a stick, alternating low and high values a zigzag."""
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


def zigzag_values(n, low):
    """low, low + n - 1, low + 1, low + n - 2, ...: each value lands on the other side of the one
    before, so the BST is a zigzag n levels deep."""
    out, lo, hi = [], low, low + n - 1
    while lo <= hi:
        out.append(lo)
        lo += 1
        if lo <= hi:
            out.append(hi)
            hi -= 1
    return out


EXAMPLE = [8, 3, 12, 1, 5, 10, 15]
# 3,000 distinct even values in a random order: about 25 levels deep. Any odd value is absent.
BIG_VALUES = random.Random(190).sample(range(2, 10**7 + 1, 2), 3000)
BIG = bst(BIG_VALUES)

SHOWN = [
    {"name": "Example 1", "args": (EXAMPLE, 12), "expect": [12, 10, 15]},
    {"name": "Example 2", "args": (EXAMPLE, 6), "expect": []},
    {
        "name": "Example 3",
        "args": ([20, 10, 30, None, 15, 25, None, None, 18], 10),
        "expect": [10, None, 15, None, 18],
    },
]

HIDDEN = [
    {"name": "one node, found", "args": ([7], 7), "expect": [7]},
    {"name": "one node, absent", "args": ([7], 3), "expect": []},
    {"name": "the root: the whole tree", "args": (EXAMPLE, 8), "expect": EXAMPLE},
    {"name": "a leaf on the far left", "args": (EXAMPLE, 1), "expect": [1]},
    {"name": "smaller than every value", "args": ([50, 30, 70, 20, 40, 60, 80], 5), "expect": []},
    {"name": "larger than every value", "args": ([50, 30, 70, 20, 40, 60, 80], 99), "expect": []},
    {
        "name": "absent, between a node and its child",
        "args": ([50, 30, 70, 20, 40, 60, 80], 35),
        "expect": [],
    },
    {
        "name": "only left children, found at the bottom",
        "args": (bst(range(1000, 0, -1)), 1),
        "expect": [1],
    },
    {
        "name": "only right children, found near the bottom",
        "args": (bst(range(1, 1001)), 998),
        "expect": [998, None, 999, None, 1000],
    },
    {
        "name": "1,000-level zigzag, found deep",
        "args": (bst(zigzag_values(1000, 9_000_001)), 9_000_480),
    },
    {"name": "1,000-level zigzag, absent", "args": (bst(zigzag_values(1000, 2)), 1)},
    {
        "name": "3,000 nodes, found three levels down",
        "args": (BIG, next(v for v in BIG[7:] if v is not None)),
    },
    {"name": "3,000 nodes, found at a leaf", "args": (BIG, BIG_VALUES[-1])},
    {"name": "3,000 nodes, absent", "args": (BIG, sorted(BIG_VALUES)[1500] + 1), "expect": []},
]


def brute(values, val):
    """Ignore the ordering: look at every node until one holds val, then write out its subtree."""
    root = parse(values)
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        if node[0] == val:
            return level_order(node)
        stack.extend(child for child in (node[1], node[2]) if child is not None)
    return []


def random_cases(rng: random.Random):
    for n in range(1, 17):
        for _ in range(12):
            values = rng.sample(range(1, 40), n)
            target = rng.choice(values) if rng.random() < 0.7 else rng.randint(1, 40)
            yield (bst(values), target)
