"""Tests for Flatten Binary Tree to Linked List. Trees are written in level order with None for a
missing child. flatten() changes the tree in place and returns nothing; the runner then writes
the same root's tree in level order. A flattened tree is a chain of right children, so its level
order has a None (the missing left child) before every value after the first.

The time-limited test is a chain of 985 left children with a balanced block of 8,000 nodes below
it (1,000 levels). Flattening both subtrees and then walking to the end of the left one to attach
the right costs about 985 x 8,000 steps there; the solution's walks add up to under 2n."""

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


def stick(n, turns):
    """A path of n nodes; node i+1 hangs off node i on the side turns[i % len(turns)]."""
    root = node = [1, None, None]
    for i in range(1, n):
        child = [(i + 1) % 100, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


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


def tall_and_wide(chain, block, seed):
    """`chain` nodes, each the left child of the one before, then a balanced block of `block`
    nodes below the last. Single-digit values keep the JSON short."""
    rng = random.Random(seed)

    def balanced(n):
        if n == 0:
            return None
        left = (n - 1) // 2
        return [rng.randint(0, 9), balanced(left), balanced(n - 1 - left)]

    root = node = [rng.randint(0, 9), None, None]
    for _ in range(chain - 1):
        node[1] = [rng.randint(0, 9), None, None]
        node = node[1]
    node[1] = balanced(block)
    return level_order(root)


SHOWN = [
    {
        "name": "Example 1",
        "args": ([4, 2, 7, 1, 3],),
        "expect": [4, None, 2, None, 1, None, 3, None, 7],
    },
    {"name": "Example 2", "args": ([8, None, 5, 6],), "expect": [8, None, 5, None, 6]},
    {"name": "Example 3", "args": ([],), "expect": []},
]

HIDDEN = [
    {"name": "one node", "args": ([0],), "expect": [0]},
    {
        "name": "already a chain of right children",
        "args": ([1, None, 2, None, 3],),
        "expect": [1, None, 2, None, 3],
    },
    {
        "name": "only left children",
        "args": ([1, 2, None, 3],),
        "expect": [1, None, 2, None, 3],
    },
    {
        "name": "a left subtree with its own right child",
        "args": ([6, 3, 9, None, 4, 8],),
        "expect": [6, None, 3, None, 4, None, 9, None, 8],
    },
    {"name": "zigzag", "args": (stick(7, "LR"),)},
    {
        "name": "perfect tree, 15 nodes",
        "args": (list(range(1, 16)),),
        "expect": [1, None, 2, None, 4, None, 8, None, 9, None, 5, None, 10, None, 11, None, 3]
        + [None, 6, None, 12, None, 13, None, 7, None, 14, None, 15],
    },
    {
        "name": "repeated values",
        "args": ([7, 7, 7, None, 7],),
        "expect": [7, None, 7, None, 7, None, 7],
    },
    {"name": "negative values", "args": ([-1, -2, -3, None, -4, -5, None, -6],)},
    {"name": "1,000 levels", "args": (stick(1000, "L"),)},
    {"name": "2,000 nodes, random shape", "args": (random_tree(random.Random(177), 2000, 0, 9),)},
    {
        "name": "a chain of 985 nodes above 8,000 more",
        "args": (tall_and_wide(985, 8000, 177),),
        "limit_ms": 40,
    },
]


def brute(values):
    """The flattened tree is the pre-order sequence as a chain of right children: in level
    order, each value after the first comes after a None (its missing left child)."""
    root = parse(values)
    order, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        order.append(node[0])
        stack += [c for c in (node[2], node[1]) if c is not None]
    out = []
    for i, value in enumerate(order):
        out += [value] if i == 0 else [None, value]
    return out


def naive(values):
    """The plausible slow solution: flatten both subtrees, then walk to the end of the flattened
    left one to attach the right one. Each walk is as long as the left subtree: O(n * h)."""

    def flatten(node):
        if node is None:
            return
        flatten(node[1])
        flatten(node[2])
        if node[1] is not None:
            tail = node[1]
            while tail[2] is not None:
                tail = tail[2]
            tail[2] = node[2]
            node[2], node[1] = node[1], None

    root = parse(values)
    flatten(root)
    return level_order(root)


def random_cases(rng: random.Random):
    for n in range(16):
        for _ in range(12):
            yield (random_tree(rng, n, -9, 9),)
    for _ in range(20):
        yield (stick(rng.randint(1, 25), rng.choice(["L", "R", "LR", "RRL"])),)
