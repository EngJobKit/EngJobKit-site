"""Tests for All Nodes Distance K in Binary Tree. Trees are written in level order with None for
a missing child; the runner builds the TreeNode tree before calling distanceK. Values are
distinct, so the target is given as a value. Any order of the answer is accepted.

The slow approach (naive() below) works out each node's distance to the target on its own: it
climbs from the node through the parent pointers until it meets an ancestor of the target,
O(n * h). The time-limited test hangs a perfect tree of 8,191 nodes below a 985-node stick, with
the target near the top: every node of the perfect tree climbs about 985 steps, about 8 million
in all (about 0.4 s), against one visit per node for the BFS (about 2 ms). The tree is already
998 levels deep, so the limit is 150 ms rather than 500."""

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


def stick(values, turns):
    """A path through the given values; node i+1 hangs off node i on the side
    turns[i % len(turns)] ('L' or 'R')."""
    root = node = [values[0], None, None]
    for i, value in enumerate(values[1:]):
        child = [value, None, None]
        node[1 if turns[i % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


def random_tree(rng, n, high=10_000):
    """n nodes with distinct values in a random shape: each new node takes a random free slot."""
    values = rng.sample(range(high + 1), n)
    root = [values[0], None, None]
    slots = [(root, 1), (root, 2)]
    for value in values[1:]:
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side = slots.pop()
        child = [value, None, None]
        parent[side] = child
        slots += [(child, 1), (child, 2)]
    return level_order(root)


def bush_on_a_stick(stick_len, bush_levels, seed):
    """A stick of stick_len nodes going down from the root (alternating sides), and a perfect
    tree of bush_levels levels hanging from its last node. Values are a shuffled 0..n-1.
    Returns the tree and the value of the stick's fourth node, the target."""
    n = stick_len + 2**bush_levels - 1
    values = random.Random(seed).sample(range(n), n)
    root = node = [values[0], None, None]
    for i in range(1, stick_len):
        child = [values[i], None, None]
        node[1 + i % 2] = child
        node = child
    bush = [[v, None, None] for v in values[stick_len:]]
    for i, b in enumerate(bush):
        if 2 * i + 2 < len(bush):
            b[1], b[2] = bush[2 * i + 1], bush[2 * i + 2]
    node[1] = bush[0]
    return level_order(root), values[3]


EXAMPLE = [6, 2, 9, 0, 4, 7, None, None, None, 3, 5, None, 8]
BIG = random_tree(random.Random(193), 3000)
TAIL, TAIL_TARGET = bush_on_a_stick(985, 13, 1930)

SHOWN = [
    {"name": "Example 1", "args": (EXAMPLE, 2, 2), "expect": [3, 5, 9]},
    {"name": "Example 2", "args": (EXAMPLE, 8, 4), "expect": [2]},
    {"name": "Example 3", "args": ([1], 1, 3), "expect": []},
]

HIDDEN = [
    {"name": "k = 0 is the target itself", "args": (EXAMPLE, 9, 0), "expect": [9]},
    {"name": "one node, k = 0", "args": ([0], 0, 0), "expect": [0]},
    {"name": "the root's children", "args": (EXAMPLE, 6, 1), "expect": [2, 9]},
    {"name": "from a leaf, up and over the root", "args": (EXAMPLE, 3, 4), "expect": [9]},
    {"name": "a sibling and a grandparent", "args": (EXAMPLE, 5, 2), "expect": [2, 3]},
    {"name": "k beyond the farthest node", "args": (EXAMPLE, 0, 6), "expect": []},
    {
        "name": "one node each way along a stick",
        "args": (stick(list(range(10)), "LR"), 4, 3),
        "expect": [1, 7],
    },
    {
        "name": "a perfect tree, from a leaf",
        "args": (list(range(15)), 7, 4),
        "expect": [9, 10, 2],
    },
    {
        "name": "1,000-level zigzag, both directions",
        "args": (stick(list(range(1000)), "RL"), 500, 300),
        "expect": [200, 800],
    },
    {
        "name": "1,000-level zigzag, target at the bottom",
        "args": (stick(list(range(1000)), "LR"), 999, 999),
    },
    {"name": "3,000 nodes, random shape", "args": (BIG, BIG[0], 7)},
    {
        "name": "3,000 nodes, from a deep node",
        "args": (BIG, next(v for v in reversed(BIG) if v is not None), 12),
    },
    {
        "name": "a perfect tree below a long stick",
        "args": (TAIL, TAIL_TARGET, 990),
        "limit_ms": 150,
    },
]


def brute(values, target, k):
    """Distance through the lowest common ancestor: write down every node's path from the root;
    two paths share a prefix down to the common ancestor, and the distance is what's left of
    each path after it."""
    root = parse(values)
    paths = {}
    stack = [(root, [root[0]])]
    while stack:
        node, path = stack.pop()
        paths[node[0]] = path
        for child in (node[1], node[2]):
            if child is not None:
                stack.append((child, path + [child[0]]))
    goal = paths[target]
    out = []
    for value, path in paths.items():
        common = 0
        while common < min(len(path), len(goal)) and path[common] == goal[common]:
            common += 1
        if len(path) + len(goal) - 2 * common == k:
            out.append(value)
    return out


def naive(values, target, k):
    """Each node on its own: climb from it through the parents until reaching an ancestor of the
    target, whose distance to the target is known. Correct, but O(n * h)."""
    root = parse(values)
    parent, nodes, stack = {root[0]: None}, [], [root]
    while stack:
        node = stack.pop()
        nodes.append(node[0])
        for child in (node[1], node[2]):
            if child is not None:
                parent[child[0]] = node[0]
                stack.append(child)
    up = {}  # the target's ancestors (and itself) -> distance to the target
    a, d = target, 0
    while a is not None:
        up[a] = d
        a, d = parent[a], d + 1
    out = []
    for v in nodes:
        u, climbed = v, 0
        while u not in up:
            u, climbed = parent[u], climbed + 1
        if climbed + up[u] == k:
            out.append(v)
    return out


def random_cases(rng: random.Random):
    for n in range(1, 17):
        for _ in range(12):
            values = random_tree(rng, n, 40)
            present = [v for v in values if v is not None]
            yield (values, rng.choice(present), rng.randint(0, 6))
