"""Tests for Average of Levels in Binary Tree. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree. The answers are floats, so checker.py
accepts each average within 1e-5.

Several tests put values near 2^31 on one level: their sum overflows a 32-bit int, which catches
Java and C++ solutions that add in an int.

The time-limited test is a perfect tree of 8,191 nodes with a 987-node tail, as in Binary Tree
Level Order Traversal: one walk from the root per level (naive() below) passes through the
perfect part once per level, about 8.6 million visits (about a second), while BFS visits each
node once (a few ms). The input is already about 80 KB and 1,000 levels deep, so the limit is
250 ms rather than 500."""

import random
from collections import deque

INT_MAX, INT_MIN = 2**31 - 1, -(2**31)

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


def stick(n, turns):
    """A path of n nodes; node i+1 hangs off node i on the side turns[i % len(turns)]."""
    root = node = [1, None, None]
    for i in range(1, n):
        child = [(i * 37) % 201 - 100, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


def broom(levels, tail):
    """A perfect tree of `levels` levels with a zigzag of `tail` more nodes below its leftmost
    leaf: many shallow nodes and a great height, the worst case for one walk per level."""
    nodes = [[i % 10, None, None] for i in range(2**levels - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node[1], node[2] = nodes[2 * i + 1], nodes[2 * i + 2]
    node = nodes[2 ** (levels - 1) - 1]  # the leftmost leaf
    for i in range(tail):
        child = [i % 10, None, None]
        node[1 + i % 2] = child
        node = child
    return level_order(nodes[0])


def random_tree(rng, n, low=INT_MIN, high=INT_MAX):
    """n nodes in a random shape: each new node takes a random free child slot."""
    if n == 0:
        return []
    root = [rng.randint(low, high), None, None]
    slots = [(root, 1), (root, 2)]
    for _ in range(n - 1):
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side = slots.pop()
        child = [rng.randint(low, high), None, None]
        parent[side] = child
        slots += [(child, 1), (child, 2)]
    return level_order(root)


SHOWN = [
    {
        "name": "Example 1",
        "args": ([4, 7, 2, 1, None, 6, 9],),
        "expect": [4.0, 4.5, 16 / 3],
    },
    {"name": "Example 2", "args": ([-3, 8, 5, None, 10],), "expect": [-3.0, 6.5, 10.0]},
    {
        "name": "Example 3",
        "args": ([INT_MAX, INT_MAX, INT_MAX],),
        "expect": [2147483647.0, 2147483647.0],
    },
]

HIDDEN = [
    {"name": "one node", "args": ([0],), "expect": [0.0]},
    {"name": "only left children", "args": ([1, 2, None, 3],), "expect": [1.0, 2.0, 3.0]},
    {"name": "a third", "args": ([5, 1, 2, 0, 0, 1],), "expect": [5.0, 1.5, 1 / 3]},
    {"name": "negative values", "args": ([-1, -2, -4, -7, None, None, -8],)},
    {"name": "a level that sums to zero", "args": ([9, -6, 6, 5, -5, 1, -1],)},
    {"name": "8 smallest values on one level", "args": ([INT_MIN] * 15,)},
    {"name": "8 largest values on one level", "args": ([INT_MAX] * 15,)},
    {"name": "largest and smallest mixed", "args": ([0, INT_MAX, INT_MIN, INT_MAX, INT_MAX, 1],)},
    {"name": "1,000 levels", "args": (stick(1000, "LLR"),)},
    {"name": "4,000 nodes, random shape", "args": (random_tree(random.Random(182), 4000),)},
    {"name": "a perfect tree with a long tail", "args": (broom(13, 987),), "limit_ms": 250},
]


def brute(values):
    """Depth-first instead of breadth-first: add each value to the running sum and count for its
    depth, then divide."""
    root = parse(values)
    sums, counts = [], []
    stack = [(root, 0)] if root else []
    while stack:
        node, depth = stack.pop()
        if depth == len(sums):
            sums.append(0)
            counts.append(0)
        sums[depth] += node[0]
        counts[depth] += 1
        for child in (node[1], node[2]):
            if child is not None:
                stack.append((child, depth + 1))
    return [s / c for s, c in zip(sums, counts, strict=True)]


def naive(values):
    """One walk per level: find the height, then for each depth walk down from the root and
    collect the values at that depth. Correct, but O(n * h)."""
    root = parse(values)

    def height(node):
        return 0 if node is None else 1 + max(height(node[1]), height(node[2]))

    def collect(node, depth, out):
        if node is None:
            return
        if depth == 0:
            out.append(node[0])
            return
        collect(node[1], depth - 1, out)
        collect(node[2], depth - 1, out)

    averages = []
    for depth in range(height(root)):
        level = []
        collect(root, depth, level)
        averages.append(sum(level) / len(level))
    return averages


def random_cases(rng: random.Random):
    for n in range(1, 16):
        for _ in range(10):
            yield (random_tree(rng, n, -9, 9),)
    for _ in range(30):
        yield (random_tree(rng, rng.randint(1, 40)),)
    for _ in range(20):
        yield (stick(rng.randint(1, 25), rng.choice(["L", "R", "LR", "RRL"])),)
