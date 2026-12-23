"""Tests for Path Sum. Trees are written in level order with None for a missing child; the
runner builds the TreeNode tree before calling hasPathSum(root, targetSum).

Every approach visits each node once, so there is no time-limited test: the large trees check
correctness at scale (and recursion 1,000 levels deep)."""

import random
from collections import deque

# Test trees are built as nested [value, left, right] lists, then written in level order.


def level_order(root):
    """Nested lists to level order, with None for a missing child and the trailing Nones
    removed: the notation the tests use."""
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


def leaf_sums(values):
    """Every root-to-leaf sum, in the order a pre-order walk meets the leaves."""
    root = parse(values)
    sums, stack = [], [(root, 0)] if root else []
    while stack:
        node, above = stack.pop()
        total = above + node[0]
        if node[1] is None and node[2] is None:
            sums.append(total)
        for child in (node[2], node[1]):
            if child is not None:
                stack.append((child, total))
    return sums


def stick(rng, n, turns, low=-1000, high=1000):
    """A path of n random values; node i+1 hangs off node i on the side turns[i % len(turns)]."""
    root = node = [rng.randint(low, high), None, None]
    for i in range(1, n):
        child = [rng.randint(low, high), None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


def random_tree(rng, n, low=-1000, high=1000):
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


def missing_target(values, rng):
    """A target that no root-to-leaf path adds up to, close to the real sums."""
    sums = set(leaf_sums(values))
    while True:
        target = rng.choice(sorted(sums)) + rng.choice([-1, 1]) * rng.randint(1, 3)
        if target not in sums:
            return target


DEEP = stick(random.Random(178), 1000, "LRR")
BIG = random_tree(random.Random(8), 4000, -99, 99)
DEEP_SUM = sum(v for v in DEEP if v is not None)  # the stick's only root-to-leaf path
# A perfect tree in level order: the first 31 nodes have two children each, the last 32 are
# leaves. The last leaf's 500 makes its path the only one that adds up to its sum.
FULL = [(i * 7) % 19 - 9 for i in range(62)] + [500]

SHOWN = [
    {"name": "Example 1", "args": ([3, 9, -2, None, None, 6, 1], 7), "expect": True},
    {"name": "Example 2", "args": ([3, 9, -2, None, None, 6, 1], 1), "expect": False},
    {"name": "Example 3", "args": ([], 0), "expect": False},
]

HIDDEN = [
    {"name": "one node, equal to the target", "args": ([5], 5), "expect": True},
    {"name": "one node, not equal", "args": ([5], 4), "expect": False},
    {"name": "one node of 0, target 0", "args": ([0], 0), "expect": True},
    {"name": "a node with one child is not a leaf", "args": ([1, 2], 1), "expect": False},
    {
        "name": "the sum passes the target, then comes back down",
        "args": ([5, 10, None, -8], 7),
        "expect": True,
    },
    {
        "name": "the target is hit halfway down, not at a leaf",
        "args": ([1, -1, None, 5], 0),
        "expect": False,
    },
    {"name": "negative values", "args": ([-2, None, -3], -5), "expect": True},
    {"name": "zeros", "args": ([0, 0, 0, 0], 0), "expect": True},
    {"name": "only the last leaf matches", "args": (FULL, leaf_sums(FULL)[-1]), "expect": True},
    {"name": "1,000 levels, the one path matches", "args": (DEEP, DEEP_SUM), "expect": True},
    {"name": "1,000 levels, off by one", "args": (DEEP, DEEP_SUM + 1), "expect": False},
    {
        "name": "4,000 nodes, a path matches",
        "args": (BIG, leaf_sums(BIG)[len(leaf_sums(BIG)) // 2]),
        "expect": True,
    },
    {
        "name": "4,000 nodes, no path matches",
        "args": (BIG, missing_target(BIG, random.Random(9))),
        "expect": False,
    },
]


def brute(root, targetSum):
    """List every root-to-leaf sum and look for the target."""
    return targetSum in leaf_sums(root)


def random_cases(rng: random.Random):
    for n in range(12):
        for _ in range(12):
            values = random_tree(rng, n, -5, 5)
            sums = leaf_sums(values)
            if sums and rng.random() < 0.5:
                yield (values, rng.choice(sums))
            else:
                yield (values, rng.randint(-10, 10))
    for _ in range(30):
        values = stick(rng, rng.randint(1, 20), rng.choice(["L", "R", "LR"]), -5, 5)
        yield (values, rng.choice([sum(v for v in values if v is not None), rng.randint(-9, 9)]))
