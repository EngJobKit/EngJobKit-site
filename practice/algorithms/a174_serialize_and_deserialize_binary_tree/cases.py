"""Tests for Serialize and Deserialize Binary Tree. The method under test is roundTrip(root),
which returns deserialize(serialize(root)): the runner builds the tree from its level order (None
for a missing child), calls roundTrip, and writes the returned tree back in level order (checking
that no node is reachable twice). The expected answer is always the input tree itself.

Every sensible format is O(n) both ways, so there is no time-limited test: the large trees check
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


def stick(n, turns, low=-1000, high=1000, seed=0):
    """A path of n random values; node i+1 hangs off node i on the side turns[i % len(turns)]."""
    rng = random.Random(seed)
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


def same(values, name):
    """A case whose expected answer is the input tree."""
    return {"name": name, "args": (values,), "expect": values}


SHOWN = [
    same([6, -3, 10, None, 7, 9], "Example 1"),
    same([], "Example 2"),
    same([5, 5, None, 5], "Example 3"),
]

HIDDEN = [
    same([0], "one node holding 0"),
    same([1, 2], "only a left child"),
    same([1, None, 2], "only a right child"),
    same([-1000, 1000, -999, None, 10, -10], "negative and multi-digit values"),
    same([0, 0, None, 0, 0], "zeros are values, not missing nodes"),
    same([-1, -1, -1, None, -1], "minus one is a value too"),
    same([1, 11, 111, None, 1111, 11], "digits that would run together without a separator"),
    same(list(range(1, 16)), "perfect tree, 15 nodes"),
    {"name": "zigzag", "args": (stick(9, "LR", seed=1),)},
    {"name": "1,000 levels, only left children", "args": (stick(1000, "L", seed=174),)},
    {"name": "1,000 levels, mixed turns", "args": (stick(1000, "RRL", seed=2),)},
    {"name": "4,000 nodes, random shape", "args": (random_tree(random.Random(174), 4000),)},
]


def brute(values):
    """A correct round trip gives back the same tree, so the answer is the input (rebuilt and
    written out again, which also normalizes the notation)."""
    return level_order(parse(values))


def random_cases(rng: random.Random):
    for n in range(16):
        for _ in range(12):
            yield (random_tree(rng, n),)
    for _ in range(20):
        yield (stick(rng.randint(1, 25), rng.choice(["L", "R", "LR"]), seed=rng.random()),)
