"""Tests for Delete Node in a BST. Trees are written in level order with None for a missing
child; the runner builds the TreeNode tree, calls deleteNode and writes the returned tree back in
level order. Several trees are right, so checker.py accepts any BST holding exactly the input's
values minus key.

Rebuilding the whole tree without the key (brute() below) is O(n), and the runner spends O(n)
anyway building the tree and writing it back, so no time limit can tell it from the O(h)
deletion: the large trees check correctness at scale (and searches 1,000 levels deep)."""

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


def insert_all(values):
    """Insert distinct values in the given order into an empty BST; return the nested root.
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
    return root


def bst(values):
    return level_order(insert_all(values))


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


def deep_full_node(root, min_depth):
    """The value of the first node at depth min_depth or more (in level order) with two
    children: deleting it exercises the successor case far from the root."""
    queue = deque([(root, 0)])
    while queue:
        node, depth = queue.popleft()
        if depth >= min_depth and node[1] and node[2]:
            return node[0]
        queue.extend((child, depth + 1) for child in (node[1], node[2]) if child)
    raise ValueError("no such node")


BIG_ROOT = insert_all(random.Random(191).sample(range(-100_000, 100_001), 5000))
BIG = level_order(BIG_ROOT)
EXAMPLE = [50, 30, 70, 20, 40, 60, 80]
ZIGZAG = zigzag_values(1000, -500)

SHOWN = [
    {"name": "Example 1", "args": (EXAMPLE, 30), "expect": [50, 40, 70, 20, None, 60, 80]},
    {
        "name": "Example 2",
        "args": ([10, 5, 15, None, 7, None, 20], 15),
        "expect": [10, 5, 20, None, 7],
    },
    {"name": "Example 3", "args": ([10, 5, 15], 12), "expect": [10, 5, 15]},
]

HIDDEN = [
    {"name": "empty tree", "args": ([], 5), "expect": []},
    {"name": "one node, deleted", "args": ([4], 4), "expect": []},
    {"name": "one node, key absent", "args": ([4], 9), "expect": [4]},
    {"name": "a leaf", "args": (EXAMPLE, 60)},
    {"name": "the root, with two children", "args": (EXAMPLE, 50)},
    {"name": "the root, with only a left child", "args": ([8, 4, None, 2, 6], 8)},
    {"name": "the root, with only a right child", "args": ([8, None, 12, 10, 14], 8)},
    {
        "name": "the successor is the right child itself",
        "args": ([20, 10, 30, None, None, None, 40], 20),
    },
    {
        "name": "the successor has a right subtree to keep",
        "args": (bst([50, 30, 80, 60, 90, 65, 62, 70]), 50),
    },
    {"name": "negative values", "args": (bst([-5, -50, 40, -70, -20, 0, 90]), -5)},
    {"name": "1,000 levels, only left children: the bottom", "args": (bst(range(1000, 0, -1)), 1)},
    {"name": "1,000 levels, only right children: the root", "args": (bst(range(1, 1001)), 1)},
    {"name": "1,000-level zigzag: a node in the middle", "args": (bst(ZIGZAG), ZIGZAG[500])},
    {"name": "5,000 nodes, random: the root", "args": (BIG, BIG[0])},
    {
        "name": "5,000 nodes, random: two children, deep down",
        "args": (BIG, deep_full_node(BIG_ROOT, 8)),
    },
]


def brute(values, key):
    """Rebuild from scratch: insert every value except key, in the input's level order, into an
    empty BST. Inserting keeps the BST rule, so the result is a right answer."""
    return bst([v for v in values if v is not None and v != key])


def random_cases(rng: random.Random):
    for n in range(0, 16):
        for _ in range(12):
            values = rng.sample(range(-30, 31), n)
            key = rng.choice(values) if values and rng.random() < 0.75 else rng.randint(-31, 31)
            yield (bst(values), key)
