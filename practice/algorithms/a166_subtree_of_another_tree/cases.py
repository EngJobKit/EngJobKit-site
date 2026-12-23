"""Tests for Subtree of Another Tree. Trees are written in level order with None for a missing
child; the runner builds both TreeNode trees before calling isSubtree.

There is no time-limited test: the O(m * n) comparison at every node is the expected answer at
these sizes, and the linear-time serialization or hashing approaches are the follow-up. The large
tests check correctness at scale, including the comparison's worst case (equal values
everywhere, so every attempt runs until the last node of subRoot: about 375,000 node
comparisons) and recursion 1,000 levels deep."""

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


def clone(root):
    """An independent copy (iterative, unlike copy.deepcopy on a 1,000-level tree)."""
    return parse(level_order(root))


def all_nodes(root):
    """(node, parent, side) for every node, in level order."""
    out, queue = [], deque([(root, None, 0)] if root else [])
    while queue:
        node, parent, side = queue.popleft()
        out.append((node, parent, side))
        for s in (1, 2):
            if node[s] is not None:
                queue.append((node[s], node, s))
    return out


def chain(n, turns, start=1, value=None):
    """A path of n nodes as a nested tree; node i+1 hangs off node i on the side
    turns[i % len(turns)] ('L' or 'R'). Values count up from start, or are all `value`.
    Returns (top, bottom)."""
    top = node = [start % 100 if value is None else value, None, None]
    for i in range(1, n):
        child = [(start + i) % 100 if value is None else value, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return top, node


def random_nested(rng, n, low, high):
    """n nodes in a random shape: each new node takes a random free child slot."""
    root = [rng.randint(low, high), None, None]
    slots = [(root, 1), (root, 2)]
    for _ in range(n - 1):
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side = slots.pop()
        child = [rng.randint(low, high), None, None]
        parent[side] = child
        slots += [(child, 1), (child, 2)]
    return root


def size(root):
    return len(all_nodes(root))


def deep_right_match():
    top, bottom = chain(6, "RRL")
    bottom[2] = [7, [8, None, None], [9, None, None]]
    return level_order(top)


def equal_values_last_differs():
    """root: 1,000 zeros, each the left child of the one before. subRoot: 500 zeros shaped the
    same, except the last holds 1. Every attempt matches until subRoot's last node."""
    root = chain(1000, "L", value=0)[0]
    sub, last = chain(500, "L", value=0)
    last[0] = 1
    return level_order(root), level_order(sub)


TALL = chain(1000, "LLR")[0]
BIG = random_nested(random.Random(166), 2000, 0, 3)
# A subtree of BIG with a few hundred nodes, and a copy of it with its last leaf moved across.
PIECE = next(node for node, _, _ in all_nodes(BIG) if 300 <= size(node) <= 900)


def piece_with_leaf_moved():
    other = clone(PIECE)
    node, parent, side = all_nodes(other)[-1]
    parent[side], parent[3 - side] = None, node
    return level_order(other)


SHOWN = [
    {
        "name": "Example 1",
        "args": ([6, 4, 9, 2, 5, None, 11], [4, 2, 5]),
        "expect": True,
    },
    {
        "name": "Example 2",
        "args": ([6, 4, 9, 2, 5, None, 11, None, None, 3], [4, 2, 5]),
        "expect": False,
    },
    {"name": "Example 3", "args": ([3, 3, 3, None, None, 1, 2], [3, 1, 2]), "expect": True},
]

HIDDEN = [
    {"name": "the whole tree", "args": ([1, 2, 3, None, 4], [1, 2, 3, None, 4]), "expect": True},
    {"name": "a single leaf", "args": ([1, 2, 3], [3]), "expect": True},
    {"name": "the value is there, but not as a leaf", "args": ([1, 2, 3, 4], [2]), "expect": False},
    {"name": "subRoot is bigger than root", "args": ([1], [1, 2]), "expect": False},
    {"name": "the top matches, but root goes deeper", "args": ([1, 2, 3], [1, 2]), "expect": False},
    {
        "name": "same values, child on the other side",
        "args": ([1, 2, None, 3], [2, None, 3]),
        "expect": False,
    },
    {"name": "a value ending in subRoot's value", "args": ([12, 3], [2, 3]), "expect": False},
    {"name": "mirror image", "args": ([0, 5, None, 1, 2], [5, 2, 1]), "expect": False},
    {
        "name": "the match is deep on the right",
        "args": (deep_right_match(), [7, 8, 9]),
        "expect": True,
    },
    {"name": "zeros", "args": ([0, 0, 0, 0], [0, 0]), "expect": True},
    {
        "name": "all values equal, no matching shape",
        "args": ([-1] * 15, [-1, -1, -1, -1]),
        "expect": False,
    },
    {
        "name": "1,000 levels, subRoot is the bottom half",
        "args": (level_order(TALL), level_order(all_nodes(TALL)[500][0])),
        "expect": True,
    },
    {
        "name": "1,000 equal values in a row, subRoot's last value differs",
        "args": equal_values_last_differs(),
        "expect": False,
    },
    {
        "name": "2,000 nodes, subRoot is one of its subtrees",
        "args": (level_order(BIG), level_order(PIECE)),
        "expect": True,
    },
    {
        "name": "2,000 nodes, subRoot has one leaf moved",
        "args": (level_order(BIG), piece_with_leaf_moved()),
    },
]


def brute(root, sub):
    """The level-order list with None markers identifies a tree, so compare subRoot's list with
    the list of every node's subtree."""
    target = level_order(parse(sub))
    return any(level_order(node) == target for node, _, _ in all_nodes(parse(root)))


def random_cases(rng: random.Random):
    for _ in range(300):
        a = random_nested(rng, rng.randint(1, 12), -2, 2)
        kind = rng.randrange(5)
        b = clone(rng.choice(all_nodes(a))[0])
        nodes = all_nodes(b)
        if kind == 1:  # one value changed (sometimes to the same value)
            rng.choice(nodes)[0][0] = rng.randint(-2, 2)
        elif kind == 2:  # one leaf added in a free slot
            free = [(node, s) for node, _, _ in nodes for s in (1, 2) if node[s] is None]
            node, s = rng.choice(free)
            node[s] = [rng.randint(-2, 2), None, None]
        elif kind == 3 and len(nodes) > 1:  # one leaf removed
            leaves = [t for t in nodes if t[1] is not None and t[0][1:] == [None, None]]
            _, parent, side = rng.choice(leaves)
            parent[side] = None
        elif kind == 4:  # an unrelated small tree
            b = random_nested(rng, rng.randint(1, 4), -2, 2)
        yield (level_order(a), level_order(b))
