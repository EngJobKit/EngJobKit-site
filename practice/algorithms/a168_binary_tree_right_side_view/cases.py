"""Tests for Binary Tree Right Side View. Trees are written in level order with None for a missing
child; the runner builds the TreeNode tree before calling rightSideView.

The time-limited test is a perfect tree of 8,191 nodes with a 987-node tail below its leftmost
leaf. Searching for each level's rightmost node separately (naive() below: a right-first search
per depth that stops at the first node it finds) must cross the whole perfect part for every
level of the tail, about 16 million calls (over a second), while BFS visits each node once (a few
ms). The input can't grow much more (it is already about 80 KB of JSON and 1,000 levels deep),
so the limit is 250 ms rather than 500."""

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


def stick(n, turns):
    """A path of n nodes; node i+1 hangs off node i on the side turns[i % len(turns)]."""
    root = node = [1, None, None]
    for i in range(1, n):
        child = [(i + 1) % 100, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


def broom(levels, tail):
    """A perfect tree of `levels` levels with a zigzag of `tail` more nodes below its leftmost
    leaf: every level of the tail is seen from the right, but it hangs on the far left."""
    nodes = [[i % 10, None, None] for i in range(2**levels - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node[1], node[2] = nodes[2 * i + 1], nodes[2 * i + 2]
    node = nodes[2 ** (levels - 1) - 1]  # the leftmost leaf
    for i in range(tail):
        child = [-(i % 10), None, None]
        node[1 + i % 2] = child
        node = child
    return level_order(nodes[0])


def random_tree(rng, n, low=-100, high=100):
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
    {"name": "Example 1", "args": ([8, 3, 5, None, 6, None, 2],), "expect": [8, 5, 2]},
    {"name": "Example 2", "args": ([1, 2, 3, 4, None, None, None, 7],), "expect": [1, 3, 4, 7]},
    {"name": "Example 3", "args": ([],), "expect": []},
]

HIDDEN = [
    {"name": "one node", "args": ([5],), "expect": [5]},
    {"name": "only left children", "args": (stick(4, "L"),), "expect": [1, 2, 3, 4]},
    {"name": "only right children", "args": (stick(3, "R"),), "expect": [1, 2, 3]},
    {"name": "zigzag", "args": (stick(6, "LR"),), "expect": [1, 2, 3, 4, 5, 6]},
    {"name": "perfect tree, 15 nodes", "args": (list(range(15)),), "expect": [0, 2, 6, 14]},
    {
        "name": "a right child of the left subtree",
        "args": ([1, 2, 3, None, 4],),
        "expect": [1, 3, 4],
    },
    {
        "name": "the rightmost node is a left child",
        "args": ([1, 2, 3, 4, 5, 6, None, 7, None, None, None, None, None, 8],),
        "expect": [1, 3, 6, 7, 8],
    },
    {
        "name": "negative and repeated values",
        "args": ([-1, -1, -100, 100, None, None, -1],),
        "expect": [-1, -100, -1],
    },
    {"name": "zeros", "args": ([0, 0, None, 0],), "expect": [0, 0, 0]},
    {"name": "1,000 levels", "args": (stick(1000, "LLR"),)},
    {"name": "5,000 nodes, random shape", "args": (random_tree(random.Random(168), 5000),)},
    {
        "name": "a perfect tree with a long tail on the left",
        "args": (broom(13, 987),),
        "limit_ms": 250,
    },
]


def brute(values):
    """Depth-first instead of breadth-first: a pre-order walk (node, left, right) meets each
    level's nodes from left to right, so the last value written for a depth is its rightmost."""
    root = parse(values)
    view = []
    stack = [(root, 0)] if root else []
    while stack:
        node, depth = stack.pop()
        if depth == len(view):
            view.append(None)
        view[depth] = node[0]
        for child in (node[2], node[1]):  # push right first, so left is visited first
            if child is not None:
                stack.append((child, depth + 1))
    return view


def naive(values):
    """Find the height, then search for each level's rightmost node separately: a right-first
    search that stops at the first node at that depth. Correct, but O(n * h)."""
    root = parse(values)

    def height(node):
        return 0 if node is None else 1 + max(height(node[1]), height(node[2]))

    def first_at(node, depth):
        if node is None:
            return None
        if depth == 0:
            return node[0]
        found = first_at(node[2], depth - 1)
        return found if found is not None else first_at(node[1], depth - 1)

    return [first_at(root, depth) for depth in range(height(root))]


def random_cases(rng: random.Random):
    for n in range(16):
        for _ in range(12):
            yield (random_tree(rng, n, -9, 9),)
    for _ in range(20):
        yield (stick(rng.randint(1, 25), rng.choice(["L", "R", "LR", "RRL"])),)
