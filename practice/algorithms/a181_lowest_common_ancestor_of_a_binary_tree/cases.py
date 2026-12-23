"""Tests for Lowest Common Ancestor of a Binary Tree. Trees are written in level order with None
for a missing child; the runner builds the TreeNode tree. Values are distinct, so p and q are
passed as values and the answer is the ancestor's value.

The time-limited test is a "broom": a stick of 990 nodes, each the left child of the one above,
with a perfect tree of 8,191 nodes below it, and p and q far right in the perfect part. The
top-down approach (naive() below: at each node, search the left subtree for p and for q, and go
down the side that holds both) searches almost the whole remaining tree at every level of the
stick, about 17 million node visits (several seconds), while one post-order pass visits each of
the 9,181 nodes once (a few ms)."""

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
    """A path of n nodes valued 1 to n; node i+1 hangs off node i on the side
    turns[i % len(turns)]."""
    root = node = [1, None, None]
    for i in range(1, n):
        child = [i + 1, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


def random_tree(rng, n, low=1, high=None):
    """n nodes with distinct values in a random shape: each new node takes a random free slot."""
    values = rng.sample(range(low, high if high is not None else low + 3 * n), n)
    root = [values[0], None, None]
    slots = [(root, 1), (root, 2)]
    for v in values[1:]:
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side = slots.pop()
        child = [v, None, None]
        parent[side] = child
        slots += [(child, 1), (child, 2)]
    return level_order(root)


def random_case(rng, n, low=1, high=None):
    values = random_tree(rng, n, low, high)
    p, q = rng.sample([v for v in values if v is not None], 2)
    return (values, p, q)


def broom(stick_len, levels, seed):
    """A stick of stick_len nodes going left, with a perfect tree of `levels` levels as the left
    child of its last node. Values are a shuffle of 0..n-1. p and q are two leaves near the far
    right of the perfect part, whose lowest common ancestor is two levels above them."""
    n = stick_len + 2**levels - 1
    values = list(range(n))
    random.Random(seed).shuffle(values)
    nodes = [[v, None, None] for v in values]
    for i in range(stick_len - 1):
        nodes[i][1] = nodes[i + 1]
    perfect = nodes[stick_len:]
    nodes[stick_len - 1][1] = perfect[0]
    for i, node in enumerate(perfect):
        if 2 * i + 2 < len(perfect):
            node[1], node[2] = perfect[2 * i + 1], perfect[2 * i + 2]
    return (level_order(nodes[0]), perfect[-1][0], perfect[-4][0])


SHOWN = [
    {
        "name": "Example 1",
        "args": ([7, 3, 9, 5, 1, 4, 8, None, None, 2, 6], 5, 6),
        "expect": 3,
    },
    {
        "name": "Example 2",
        "args": ([7, 3, 9, 5, 1, 4, 8, None, None, 2, 6], 1, 2),
        "expect": 1,
    },
    {"name": "Example 3", "args": ([40, 25, 31, None, 16], 16, 31), "expect": 40},
]

HIDDEN = [
    {"name": "two nodes, q is the root", "args": ([5, -3], -3, 5), "expect": 5},
    {"name": "siblings", "args": ([2, 4, 6], 6, 4), "expect": 2},
    {
        "name": "q is far below p",
        "args": ([1, 2, 3, None, 4, None, None, 5, None, 6], 2, 6),
        "expect": 2,
    },
    {
        "name": "leftmost and rightmost leaves",
        "args": ([1, 2, 3, 4, 5, 6, 7], 4, 7),
        "expect": 1,
    },
    {
        "name": "the ancestor's value is 0",
        "args": ([9, 0, 8, 1, 2, None, None, 3], 3, 2),
        "expect": 0,
    },
    {"name": "p's value is 0", "args": ([9, 0, 8, 1, 2], 0, 1), "expect": 0},
    {
        "name": "deep on the right side",
        "args": ([1, 2, 3, None, None, 4, 5, None, None, 6, 7], 6, 7),
        "expect": 5,
    },
    {
        "name": "extreme values",
        "args": ([-(10**9), 10**9, 7, -5, 999_999_999], -5, 999_999_999),
        "expect": 10**9,
    },
    {"name": "1,000 levels, q at the bottom", "args": (stick(1000, "LLR"), 400, 1000)},
    {"name": "1,000 levels, p at the bottom", "args": (stick(1000, "RL"), 1000, 999)},
    {
        "name": "6,000 nodes, random shape",
        "args": random_case(random.Random(181), 6000, 0, 10**4),
    },
    {
        "name": "a long stick above a perfect tree",
        "args": broom(990, 13, seed=1810),
        "limit_ms": 500,
    },
]


def brute(values, p, q):
    """Record every node's parent, collect p's ancestors (p included), then climb from q until
    one of them turns up."""
    parent = {values[0]: None}
    root = parse(values)
    stack = [root]
    while stack:
        node = stack.pop()
        for child in (node[1], node[2]):
            if child is not None:
                parent[child[0]] = node[0]
                stack.append(child)
    ancestors = set()
    while p is not None:
        ancestors.add(p)
        p = parent[p]
    while q not in ancestors:
        q = parent[q]
    return q


def naive(values, p, q):
    """Top-down: at each node, search its left subtree for p and for q; if both are there go
    left, if neither go right, otherwise stop here. Each step searches a whole subtree again:
    O(n * h)."""
    root = parse(values)

    def contains(node, target):
        if node is None:
            return False
        return node[0] == target or contains(node[1], target) or contains(node[2], target)

    node = root
    while True:
        if node[0] in (p, q):
            return node[0]
        p_left, q_left = contains(node[1], p), contains(node[1], q)
        if p_left and q_left:
            node = node[1]
        elif not p_left and not q_left:
            node = node[2]
        else:
            return node[0]


def random_cases(rng: random.Random):
    for n in range(2, 18):
        for _ in range(10):
            yield random_case(rng, n, -20, 20)
    for _ in range(40):
        yield random_case(rng, rng.randint(18, 60))
