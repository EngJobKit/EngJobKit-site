"""Tests for Kth Smallest Element in a BST. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree before calling kthSmallest.

There is no time-limited test. The slow approach reads all n values (a full in-order walk, or
collecting and sorting them), O(n), against stopping after k values, O(h + k); with n at most
10^4 a full walk takes a few milliseconds, which no time limit separates reliably. The large
trees check correctness at scale (k at either end and in the middle, and chains 1,000 levels
deep); the explanation says the interviewer expects the early stop."""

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
    """A BST built by inserting the values in the order given (random order: a random shape)."""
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


def balanced_bst(values):
    """A BST of the sorted values with the middle one at the root, built without recursion."""
    values = sorted(values)
    root = [None, None, None]
    stack = [(root, 0, len(values))]
    while stack:
        node, lo, hi = stack.pop()
        mid = (lo + hi) // 2
        node[0] = values[mid]
        if lo < mid:
            node[1] = [None, None, None]
            stack.append((node[1], lo, mid))
        if mid + 1 < hi:
            node[2] = [None, None, None]
            stack.append((node[2], mid + 1, hi))
    return root


def zigzag(n):
    """A BST that is a single path, turning at every step: 1, n, 2, n - 1, ..."""
    order, lo, hi = [], 1, n
    for i in range(n):
        if i % 2 == 0:
            order.append(lo)
            lo += 1
        else:
            order.append(hi)
            hi -= 1
    return insert_all(order)


TREE = [12, 6, 18, 3, 9, 15, None, None, 4]
LEFT_CHAIN = level_order(insert_all(range(10000, 0, -10)))  # 1,000 left children
RIGHT_CHAIN = level_order(insert_all(range(0, 2000, 2)))  # 1,000 right children
ZIGZAG = level_order(zigzag(1000))
PERFECT = level_order(balanced_bst(range(1, 8192)))
RANDOM = level_order(insert_all(random.Random(171).sample(range(10001), 5000)))

SHOWN = [
    {"name": "Example 1", "args": (TREE, 3), "expect": 6},
    {"name": "Example 2", "args": (TREE, 7), "expect": 18},
    {"name": "Example 3", "args": ([40, 30, None, 20, None, 10], 1), "expect": 10},
]

HIDDEN = [
    {"name": "one node", "args": ([0], 1), "expect": 0},
    {"name": "the root is the answer", "args": (TREE, 5), "expect": 12},
    {"name": "a node reached by going left then right", "args": (TREE, 2), "expect": 4},
    {"name": "the smallest is the root", "args": ([5, None, 10000, 7], 1), "expect": 5},
    {"name": "values at both extremes", "args": ([5000, 0, 10000], 3), "expect": 10000},
    {"name": "1,000 left children, k = 1", "args": (LEFT_CHAIN, 1), "expect": 10},
    {"name": "1,000 left children, k = 1,000", "args": (LEFT_CHAIN, 1000), "expect": 10000},
    {"name": "1,000 right children, k = 1,000", "args": (RIGHT_CHAIN, 1000), "expect": 1998},
    {"name": "1,000 levels, zigzag, the deepest", "args": (ZIGZAG, 501), "expect": 501},
    {"name": "8,191 nodes, k = 1", "args": (PERFECT, 1), "expect": 1},
    {"name": "8,191 nodes, the root", "args": (PERFECT, 4096), "expect": 4096},
    {"name": "8,191 nodes, k = n", "args": (PERFECT, 8191), "expect": 8191},
    {"name": "5,000 nodes, random shape", "args": (RANDOM, 3777)},
]


def brute(values, k):
    """The values of a BST in increasing order are just its values sorted, so ignore the shape."""
    return sorted(v for v in values if v is not None)[k - 1]


def random_cases(rng: random.Random):
    for _ in range(200):
        values = rng.sample(range(31), rng.randint(1, 15))
        yield (level_order(insert_all(values)), rng.randint(1, len(values)))
    for _ in range(20):
        values = rng.sample(range(100), rng.randint(1, 31))
        yield (level_order(balanced_bst(values)), rng.randint(1, len(values)))
