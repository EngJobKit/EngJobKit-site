"""Tests for Symmetric Tree. Trees are written in level order with None for a missing child; the
runner builds the TreeNode tree before calling isSymmetric.

Every approach visits each node once, so there is no time-limited test: the large trees check
correctness at scale (and recursion 1,000 levels deep)."""

import copy
import random
from collections import deque

# Test trees are built as nested [value, left, right] lists, then written in level order.


def level_order(root, right_first=False):
    """Nested lists to level order, with None for a missing child and the trailing Nones
    removed. right_first=True reads every node's children right to left: the mirror image."""
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node[0])
        first, second = (node[2], node[1]) if right_first else (node[1], node[2])
        queue.append(first)
        queue.append(second)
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


def mirror(node):
    """A mirrored copy, built without recursion (the arms can be 1,000 levels long)."""
    if node is None:
        return None
    root = [node[0], None, None]
    stack = [(node, root)]
    while stack:
        src, dst = stack.pop()
        for src_side, dst_side in ((1, 2), (2, 1)):
            if src[src_side] is not None:
                dst[dst_side] = [src[src_side][0], None, None]
                stack.append((src[src_side], dst[dst_side]))
    return root


def random_shape(rng, n, low=-100, high=100):
    """n nodes in a random shape: each new node takes a random free child slot."""
    if n == 0:
        return None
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


def nodes_of(root):
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        if node is not None:
            out.append(node)
            stack += [node[1], node[2]]
    return out


def symmetric(rng, half, low=-100, high=100):
    """A random left subtree of `half` nodes and its mirror image on the right."""
    left = random_shape(rng, half, low, high)
    return [rng.randint(low, high), left, mirror(left)]


def broken(rng, root):
    """A copy of a symmetric tree with one change on the right side: a value changed or a
    leaf removed."""
    root = copy.deepcopy(root)
    right = nodes_of(root[2])
    if rng.random() < 0.5:
        node = rng.choice(right)
        node[0] = node[0] + rng.choice([-1, 1])
    else:
        parents = [n for n in right if any(c and c[1] is None and c[2] is None for c in n[1:])]
        if not parents:
            rng.choice(right)[0] += 1
            return root
        parent = rng.choice(parents)
        side = rng.choice(
            [s for s in (1, 2) if parent[s] and not parent[s][1] and not parent[s][2]]
        )
        parent[side] = None
    return root


def v_shape(arm):
    """Two arms of `arm` nodes: the left one goes left all the way down and the right one is its
    mirror image, so the tree is arm + 1 levels deep."""
    root = [0, None, None]
    node = root
    for i in range(arm):
        node[1] = [i % 201 - 100, None, None]
        node = node[1]
    root[2] = mirror(root[1])
    return root


def deep_v_broken(arm):
    """The V shape with the bottom node of the right arm changed."""
    root = v_shape(arm)
    node = root[2]
    while node[2] is not None:
        node = node[2]
    node[0] += 1
    return root


SHOWN = [
    {"name": "Example 1", "args": ([5, 8, 8, None, 4, 4],), "expect": True},
    {"name": "Example 2", "args": ([5, 8, 8, None, 4, None, 4],), "expect": False},
    {"name": "Example 3", "args": ([6, 2, 2, 1, 3, 1, 3],), "expect": False},
]

HIDDEN = [
    {"name": "empty tree", "args": ([],), "expect": True},
    {"name": "one node", "args": ([0],), "expect": True},
    {"name": "only a left child", "args": ([1, 2],), "expect": False},
    {"name": "two different children", "args": ([1, 2, 3],), "expect": False},
    {"name": "two equal children", "args": ([1, -2, -2],), "expect": True},
    {
        "name": "in-order reads the same both ways, but not symmetric",
        "args": ([1, 2, 2, 2, None, 2],),
        "expect": False,
    },
    {
        "name": "the bottom level differs only at its ends",
        "args": ([1, 2, 2, 3, 4, 4, 3, 5, 6, 7, 8, 8, 7, 6, 9],),
        "expect": False,
    },
    {"name": "zeros", "args": ([0, 0, 0, 0, None, None, 0],), "expect": True},
    {
        "name": "4,095 nodes, symmetric",
        "args": (level_order(symmetric(random.Random(175), 2047, 0, 9)),),
        "expect": True,
    },
    {
        "name": "4,095 nodes, one change on the right",
        "args": (level_order(broken(random.Random(1), symmetric(random.Random(175), 2047, 0, 9))),),
        "expect": False,
    },
    {"name": "1,000 levels, symmetric", "args": (level_order(v_shape(999)),), "expect": True},
    {
        "name": "1,000 levels, the bottom differs",
        "args": (level_order(deep_v_broken(999)),),
        "expect": False,
    },
]


def brute(values):
    """A tree is symmetric exactly when it equals its mirror image, and level order (with None
    for missing children) pins a tree down: compare the level order read left to right with the
    one read right to left."""
    root = parse(values)
    return level_order(root) == level_order(root, right_first=True)


def random_cases(rng: random.Random):
    for _ in range(80):
        root = symmetric(rng, rng.randint(0, 7), -3, 3)
        yield (level_order(root),)
        yield (level_order(broken(rng, root)) if root[1] else [rng.randint(-3, 3)],)
    for n in range(12):
        for _ in range(4):
            yield (level_order(random_shape(rng, n, 0, 1)),)
