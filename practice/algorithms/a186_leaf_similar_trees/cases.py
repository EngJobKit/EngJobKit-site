"""Tests for Leaf-Similar Trees. Trees are written in level order with None for a missing child;
the runner builds both TreeNode trees before calling leafSimilar.

There is no time-limited test: collecting both leaf lists and comparing them is O(n), the same as
the lazy walk, so the large trees check correctness only (and 1,000-level depth). The lazy
walk's advantage, O(h) memory and stopping at the first difference, is the interview follow-up
the explanation covers."""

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


def leaf_list(values):
    """The leaf values of a level-order tree, left to right (iterative pre-order)."""
    root = parse(values)
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        if node[1] is None and node[2] is None:
            out.append(node[0])
        for child in (node[2], node[1]):
            if child is not None:
                stack.append(child)
    return out


def random_tree(rng, n, high=200):
    """n nodes in a random shape: each new node takes a random free child slot."""
    if n == 0:
        return []
    root = [rng.randint(0, high), None, None]
    slots = [(root, 1), (root, 2)]
    for _ in range(n - 1):
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side = slots.pop()
        child = [rng.randint(0, high), None, None]
        parent[side] = child
        slots += [(child, 1), (child, 2)]
    return level_order(root)


def over_leaves(rng, leaves, high=200):
    """A different tree with exactly these leaves, in order: a balanced tree whose inner nodes
    (random values) each have two children."""

    def build(lo, hi):
        if lo == hi:
            return [leaves[lo], None, None]
        mid = (lo + hi) // 2
        return [rng.randint(0, high), build(lo, mid), build(mid + 1, hi)]

    return level_order(build(0, len(leaves) - 1))


def caterpillar(leaves, spine_value=7):
    """A spine going right, with one leaf hanging to the left of each spine node, and the last
    leaf at the bottom of the spine: as deep as there are leaves."""
    root = node = [spine_value, None, None]
    for leaf in leaves[:-1]:
        node[1] = [leaf, None, None]
        node[2] = [spine_value, None, None]
        node = node[2]
    node[0] = leaves[-1]
    return level_order(root)


def stick(n, turns, bottom):
    """A path of n nodes ending in a leaf with value `bottom`; node i+1 hangs off node i on the
    side turns[i % len(turns)]."""
    root = node = [1, None, None]
    for i in range(1, n):
        child = [(i * 7) % 201, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    node[0] = bottom
    return level_order(root)


def large_pair(seed, equal):
    rng = random.Random(seed)
    first = random_tree(rng, 5000)
    leaves = leaf_list(first)
    if not equal:
        k = len(leaves) - 3  # a difference near the end, where a scan finds it last
        leaves = leaves[:k] + [(leaves[k] + 1) % 201] + leaves[k + 1 :]
    return (first, over_leaves(rng, leaves))


SHOWN = [
    {
        "name": "Example 1",
        "args": ([5, 2, 9, 4, 7, None, 1], [8, 4, 3, None, None, 7, 1]),
        "expect": True,
    },
    {
        "name": "Example 2",
        "args": ([10, 4, 6, 1, 8], [3, 8, 12, None, None, 1, 6]),
        "expect": False,
    },
    {"name": "Example 3", "args": ([1, 2, None, 3], [3]), "expect": True},
]

HIDDEN = [
    {"name": "two equal single nodes", "args": ([0], [0]), "expect": True},
    {"name": "two different single nodes", "args": ([4], [5]), "expect": False},
    {"name": "a node with one child is not a leaf", "args": ([4, 1], [1]), "expect": True},
    {"name": "same tree", "args": ([3, 1, 2], [3, 1, 2]), "expect": True},
    {
        "name": "same inner values, different leaves",
        "args": ([3, 1, 2], [3, 1, 9]),
        "expect": False,
    },
    {
        "name": "the first tree's leaves are a prefix of the second's",
        "args": ([1, 2, 3], [1, 2, 6, None, None, 3, 4]),
        "expect": False,
    },
    {
        "name": "the second tree's leaves are a prefix of the first's",
        "args": ([1, 2, 6, None, None, 3, 4], [1, 2, 3]),
        "expect": False,
    },
    {
        "name": "repeated leaf values",
        "args": ([1, 5, 5, 5, 5], [9, 5, 9, None, None, 5, 9, None, None, 5, 5]),
        "expect": False,
    },
    {
        "name": "1,000 levels against one node",
        "args": (stick(1000, "LLR", 42), [42]),
        "expect": True,
    },
    {
        "name": "a 1,000-level caterpillar against a balanced tree",
        "args": (
            caterpillar(list(range(200)) * 5),
            over_leaves(random.Random(186), list(range(200)) * 5),
        ),
        "expect": True,
    },
    {"name": "5,000 nodes, same leaves", "args": large_pair(1861, equal=True), "expect": True},
    {
        "name": "5,000 nodes, one leaf differs near the end",
        "args": large_pair(1862, equal=False),
        "expect": False,
    },
]


def brute(values1, values2):
    """Collect both leaf lists in full and compare them."""
    return leaf_list(values1) == leaf_list(values2)


def random_cases(rng: random.Random):
    for _ in range(80):
        first = random_tree(rng, rng.randint(1, 25), 5)
        yield (first, over_leaves(rng, leaf_list(first), 5))
    for _ in range(60):
        first = random_tree(rng, rng.randint(1, 25), 3)
        leaves = leaf_list(first)
        k = rng.randrange(len(leaves))
        changed = leaves[:k] + [rng.randint(0, 3)] + leaves[k + rng.randint(0, 1) :]
        yield (first, over_leaves(rng, changed or [0], 3))
    for _ in range(60):
        yield (random_tree(rng, rng.randint(1, 12), 2), random_tree(rng, rng.randint(1, 12), 2))
