"""Tests for Longest ZigZag Path in a Binary Tree. Trees are written in level order with None for
a missing child; the runner builds the TreeNode tree before calling longestZigZag.

brute() walks the zigzag from every node in both directions, O(n * h). It is also the slow
approach the time-limited test must reject. There, ten zigzag chains of 996 nodes hang below a
small perfect tree, so a walk starts at every chain node and runs to the end of its chain: about
5 million steps (about 120 ms), against one visit per node for the solution (about 1 ms). The
input can't grow (it is 90 KB of JSON and 1,000 levels deep), so the limit is 60 ms."""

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


def chain(n, turns, start=1):
    """A path of n nodes as nested lists; node i+1 hangs off node i on the side
    turns[(i - 1) % len(turns)] ('L' or 'R'). Values cycle through 1 to 9."""
    root = node = [start, None, None]
    for i in range(1, n):
        child = [(start + i - 1) % 9 + 1, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return root


def stick(n, turns):
    return level_order(chain(n, turns))


def zigzag_forest(top_levels, chain_len, chained):
    """A perfect tree of top_levels levels, and below each of its first `chained` leaves two
    zigzag chains of chain_len nodes: the leaf's left child starts one that turns right next,
    its right child one that turns left next."""
    nodes = [[i % 9 + 1, None, None] for i in range(2**top_levels - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node[1], node[2] = nodes[2 * i + 1], nodes[2 * i + 2]
    first_leaf = 2 ** (top_levels - 1) - 1
    for leaf in nodes[first_leaf : first_leaf + chained]:
        leaf[1] = chain(chain_len, "RL", 2)
        leaf[2] = chain(chain_len, "LR", 5)
    return level_order(nodes[0])


def random_tree(rng, n, low=1, high=100):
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


def long_zigzag_inside(n, zig_from, zig_len):
    """A stick of n nodes that only goes left, except for zig_len alternating turns (right
    first) below node zig_from. With the left step into node zig_from, the longest zigzag has
    zig_len + 1 steps, deep in the middle of the tree."""
    turns = ["L"] * (n - 1)
    for i in range(zig_len):
        turns[zig_from - 1 + i] = "R" if i % 2 == 0 else "L"
    return stick(n, "".join(turns))


SHOWN = [
    {"name": "Example 1", "args": ([5, 3, 8, None, 6, None, None, 2],), "expect": 3},
    {"name": "Example 2", "args": ([1, None, 2, None, 3, 4, None, None, 5, 6],), "expect": 4},
    {"name": "Example 3", "args": ([7],), "expect": 0},
]

HIDDEN = [
    {"name": "one edge", "args": ([1, 2],), "expect": 1},
    {"name": "only left children", "args": (stick(6, "L"),), "expect": 1},
    {"name": "only right children", "args": (stick(5, "R"),), "expect": 1},
    {"name": "a whole stick zigzags", "args": (stick(7, "LR"),), "expect": 6},
    {
        "name": "the step that breaks a zigzag starts the next one",
        "args": (stick(6, "RRLRL"),),
        "expect": 4,
    },
    {"name": "perfect tree, 15 nodes", "args": (list(range(1, 16)),), "expect": 3},
    {
        "name": "the longest path is deep in the left subtree",
        "args": ([1, 2, 3, 4, None, 5, 6, None, 7, None, None, None, None, 8, None, None, 9],),
        "expect": 4,
    },
    {
        "name": "repeated values",
        "args": ([4, 4, 4, None, 4, 4, None, 4, None, None, 4, None, 4, 4],),
    },
    {"name": "1,000 levels, all zigzag", "args": (stick(1000, "RL"),), "expect": 999},
    {
        "name": "1,000 levels, zigzag in the middle",
        "args": (long_zigzag_inside(1000, 400, 250),),
        "expect": 251,
    },
    {"name": "5,000 nodes, random shape", "args": (random_tree(random.Random(188), 5000, 1, 9),)},
    {
        "name": "ten zigzag chains of 996 nodes",
        "args": (zigzag_forest(4, 996, 5),),
        "limit_ms": 60,
    },
]


def brute(values):
    """From every node, walk the zigzag that starts to the left and the one that starts to the
    right until a child is missing, and keep the longest walk."""
    root = parse(values)
    best = 0
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        for first in (1, 2):
            length, current, side = 0, node, first
            while current[side] is not None:
                current = current[side]
                length += 1
                side = 3 - side  # switch between left (1) and right (2)
            best = max(best, length)
        stack.extend(child for child in (node[1], node[2]) if child is not None)
    return best


def random_cases(rng: random.Random):
    for n in range(1, 17):
        for _ in range(10):
            yield (random_tree(rng, n),)
    for _ in range(40):
        turns = "".join(rng.choice("LR") for _ in range(rng.randint(1, 6)))
        yield (stick(rng.randint(1, 30), turns),)
