"""Tests for Count Good Nodes in Binary Tree. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree before calling goodNodes.

There is no time-limited test. The slow approach compares each node with the whole path above
it, but a solver writes that as max(path), which scans the path at C speed: on a 1,000-level
tree with 16,000 nodes near the bottom it is only about 45 times slower than the O(n) walk, too
little room for a limit that the reference passes reliably in the browser (and at a tenth of it
in Java and C++). The large trees check correctness at scale, including a tall stick with a bushy
end, and recursion 1,000 levels deep; the explanation says the interviewer expects the O(n)
walk."""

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


def chain(values, turns):
    """A path holding `values` from the top down; node i+1 hangs off node i on the side
    turns[i % len(turns)]. Returns (top, bottom)."""
    top = node = [values[0], None, None]
    for i, v in enumerate(values[1:], 1):
        child = [v, None, None]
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


def lollipop(rng, handle, levels):
    """A zigzag stick of `handle` nodes whose values creep upwards, with a perfect tree of
    `levels` levels of random values hanging below it: most nodes are about 1,000 levels deep."""
    top, bottom = chain([-50 + i // 20 for i in range(handle)], "LR")
    nodes = [[rng.randint(-10, 10), None, None] for _ in range(2**levels - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node[1], node[2] = nodes[2 * i + 1], nodes[2 * i + 2]
    bottom[1] = nodes[0]
    return level_order(top)


SHOWN = [
    {"name": "Example 1", "args": ([5, 3, 8, 6, 4, None, 9],), "expect": 4},
    {"name": "Example 2", "args": ([2, 2, 1, None, 2],), "expect": 3},
    {"name": "Example 3", "args": ([-1, -5, 0, -3],), "expect": 2},
]

HIDDEN = [
    {"name": "one node", "args": ([-4],), "expect": 1},
    {
        "name": "values rise down a chain",
        "args": (level_order(chain(list(range(1, 9)), "LR")[0]),),
        "expect": 8,
    },
    {
        "name": "values fall down a chain",
        "args": (level_order(chain(list(range(8, 0, -1)), "RL")[0]),),
        "expect": 1,
    },
    {"name": "all values equal", "args": ([7] * 15,), "expect": 15},
    {"name": "good again below a bad node", "args": ([10, 1, None, 2, None, 11],), "expect": 2},
    {"name": "the largest ancestor is a grandparent", "args": ([3, 1, 4, 5, 2],), "expect": 3},
    {
        "name": "values at the extremes",
        "args": ([-10000, 10000, -10000, -10000, 10000],),
        "expect": 4,
    },
    {
        "name": "perfect tree, 31 nodes",
        "args": ([rng.randint(-9, 9) for rng in [random.Random(1)] for _ in range(31)],),
    },
    {
        "name": "1,000 levels",
        "args": (
            level_order(
                chain(
                    [rng.randint(-20, 20) for rng in [random.Random(169)] for _ in range(1000)],
                    "LLR",
                )[0]
            ),
        ),
    },
    {
        "name": "5,000 nodes, random shape",
        "args": (level_order(random_nested(random.Random(1690), 5000, -10000, 10000)),),
    },
    {
        "name": "a tall stick with a bushy end",
        "args": (lollipop(random.Random(16900), 987, 13),),
    },
]


def brute(values):
    """Breadth-first, carrying each node's path maximum: the largest of its own value and its
    parent's path maximum. A node is good when it equals its path maximum."""
    root = parse(values)
    good, queue = 0, deque([(root, root[0])])
    while queue:
        node, above = queue.popleft()  # above: the largest value on the path above node
        if node[0] >= above:
            good += 1
        for child in node[1:]:
            if child is not None:
                queue.append((child, max(above, node[0])))
    return good


def random_cases(rng: random.Random):
    for n in range(1, 16):
        for _ in range(12):
            yield (level_order(random_nested(rng, n, -5, 5)),)
    for _ in range(20):
        values = [rng.randint(-9, 9) for _ in range(rng.randint(1, 20))]
        yield (level_order(chain(values, rng.choice(["L", "R", "LR", "RRL"]))[0]),)
