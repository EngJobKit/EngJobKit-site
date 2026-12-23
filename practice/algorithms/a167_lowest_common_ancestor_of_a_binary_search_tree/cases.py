"""Tests for Lowest Common Ancestor of a Binary Search Tree. Trees are written in level order with
None for a missing child; the runner builds the TreeNode tree before calling
lowestCommonAncestor. p and q are values (all values are distinct), and the answer is a value.

There is no time-limited test. The slow approach is a general-tree search that visits every node,
O(n), against the walk down one path, O(h); but n is at most 10^4 (an input much bigger would
pass 100 KB of JSON), and a full walk of 10^4 nodes takes a few milliseconds, which no time limit
separates from a few microseconds reliably. The large trees check correctness at scale, and the
explanation says the interviewer still expects the O(h) walk."""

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


def zigzag_bst(n):
    """A BST that is a single path of n nodes, turning at every step: values close in from both
    ends (1, n, 2, n - 1, ...), so each node is the only child of the one before."""
    lo, hi, order = 1, n, []
    for i in range(n):
        if i % 2 == 0:
            order.append(lo)
            lo += 1
        else:
            order.append(hi)
            hi -= 1
    return insert_all(order)


TREE = [17, 9, 26, 3, 12, 21, 31, None, None, 10, 15]
SIGNED = level_order(insert_all([0, -50, 40, -80, -20, 10, 70, -90, -30, -10, 5, 20]))
EXTREMES = level_order(insert_all([0, -(10**9), 10**9, -(10**9) + 1, 10**9 - 1]))
DOWN = level_order(insert_all(range(1000, 0, -1)))  # each value the left child of the last
ZIGZAG = level_order(zigzag_bst(1000))
BALANCED = level_order(balanced_bst(range(1, 8192)))
RANDOM_VALUES = random.Random(167).sample(range(-5000, 5000), 4000)
RANDOM = level_order(insert_all(RANDOM_VALUES))

SHOWN = [
    {"name": "Example 1", "args": (TREE, 10, 15), "expect": 12},
    {"name": "Example 2", "args": (TREE, 3, 21), "expect": 17},
    {"name": "Example 3", "args": (TREE, 9, 15), "expect": 9},
]

HIDDEN = [
    {"name": "two nodes", "args": ([2, 1], 2, 1), "expect": 2},
    {"name": "p is below q", "args": (TREE, 10, 9), "expect": 9},
    {"name": "both on the right", "args": (TREE, 21, 31), "expect": 26},
    {"name": "p deeper than q, same side", "args": (TREE, 3, 15), "expect": 9},
    {"name": "q is the root", "args": (TREE, 31, 17), "expect": 17},
    {"name": "negative values", "args": (SIGNED, -90, -10), "expect": -50},
    {"name": "negative and positive", "args": (SIGNED, -30, 5), "expect": 0},
    {
        "name": "values at the extremes",
        "args": (EXTREMES, 10**9 - 1, -(10**9) + 1),
        "expect": 0,
    },
    {"name": "1,000 levels, all left children", "args": (DOWN, 1, 2), "expect": 2},
    {"name": "1,000 levels, zigzag, the two deepest", "args": (ZIGZAG, 500, 501)},
    {"name": "8,191 nodes, leaves at both ends", "args": (BALANCED, 1, 8191), "expect": 4096},
    {"name": "8,191 nodes, neighbouring leaves", "args": (BALANCED, 5001, 5003), "expect": 5002},
    {"name": "4,000 nodes, random shape", "args": (RANDOM, RANDOM_VALUES[-1], RANDOM_VALUES[-2])},
]


def brute(values, p, q):
    """Ignore the ordering: record every node's parent, collect p's ancestors (itself
    included), then climb from q until reaching one of them."""
    root = parse(values)
    parent, by_value, queue = {id(root): None}, {}, deque([root])
    while queue:
        node = queue.popleft()
        by_value[node[0]] = node
        for child in node[1:]:
            if child is not None:
                parent[id(child)] = node
                queue.append(child)
    ancestors, node = set(), by_value[p]
    while node is not None:
        ancestors.add(id(node))
        node = parent[id(node)]
    node = by_value[q]
    while id(node) not in ancestors:
        node = parent[id(node)]
    return node[0]


def random_cases(rng: random.Random):
    for _ in range(200):
        values = rng.sample(range(-20, 21), rng.randint(2, 15))
        p, q = rng.sample(values, 2)
        yield (level_order(insert_all(values)), p, q)
    for _ in range(20):
        values = rng.sample(range(100), rng.randint(2, 31))
        p, q = rng.sample(values, 2)
        yield (level_order(balanced_bst(values)), p, q)
