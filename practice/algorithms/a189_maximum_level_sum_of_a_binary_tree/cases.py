"""Tests for Maximum Level Sum of a Binary Tree. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree before calling maxLevelSum.

The time-limited test is a perfect tree of 8,191 nodes with a 987-node tail below it: one walk
from the root per level (naive() below) passes through the perfect part once per level, about
8.6 million visits (about a second), while BFS visits each node once (about 2 ms). The input is
already about 80 KB of JSON and 1,000 levels deep, so the limit is 250 ms rather than 500."""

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


def perfect(levels, value_of):
    """Every level full: in level order that is just 2^levels - 1 values, no gaps."""
    return [value_of(i) for i in range(2**levels - 1)]


def broom(levels, tail):
    """A perfect tree of `levels` levels with a zigzag of `tail` more nodes below its leftmost
    leaf: many shallow nodes and a great height, the worst case for one walk per level. The
    tail's values grow, so its last level holds the largest single sum."""
    nodes = [[i % 10 - 4, None, None] for i in range(2**levels - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node[1], node[2] = nodes[2 * i + 1], nodes[2 * i + 2]
    node = nodes[2 ** (levels - 1) - 1]  # the leftmost leaf
    for i in range(tail):
        child = [i * 50, None, None]
        node[1 + i % 2] = child
        node = child
    return level_order(nodes[0])


def random_tree(rng, n, low=-100_000, high=100_000):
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
    {"name": "Example 1", "args": ([4, -2, 9, 7, 1, None, -3],), "expect": 2},
    {"name": "Example 2", "args": ([1, 4, -1, 2, 1],), "expect": 2},
    {"name": "Example 3", "args": ([-5, -8, -6, None, -1],), "expect": 3},
]

HIDDEN = [
    {"name": "one node", "args": ([42],), "expect": 1},
    {"name": "one negative node", "args": ([-100000],), "expect": 1},
    {"name": "every level sums to the same", "args": ([6, 2, 4, 1, 1, 3, -1],), "expect": 1},
    {"name": "all zeros", "args": ([0, 0, 0, None, 0, 0],), "expect": 1},
    {
        "name": "a zero sum beats a negative root",
        "args": ([-1, 5, -5, -9, -9],),
        "expect": 2,
    },
    {
        "name": "the widest level isn't the best",
        "args": ([10, 3, 4, 2, 2, 2, -1],),
        "expect": 1,
    },
    {
        "name": "the root's level loses to a single deep node",
        "args": ([3, -2, -2, None, None, None, 9],),
        "expect": 3,
    },
    {
        "name": "best level in the middle",
        "args": ([1, 8, 8, -3, -4, -5, -6, 1],),
        "expect": 2,
    },
    {
        "name": "1,000 levels, largest at the bottom",
        "args": (stick(list(range(1, 1001)), "LLR"),),
        "expect": 1000,
    },
    {
        "name": "1,000 levels, a tie at the bottom and in the middle",
        "args": (stick([500 if i in (499, 999) else -1 for i in range(1000)], "RL"),),
        "expect": 500,
    },
    {
        "name": "large values: level sums in the hundreds of millions",
        "args": (perfect(13, lambda i: 100_000 if i < 4095 else -100_000),),
        "expect": 12,
    },
    {"name": "5,000 nodes, random shape", "args": (random_tree(random.Random(189), 5000),)},
    {"name": "a perfect tree with a long tail", "args": (broom(13, 987),), "limit_ms": 250},
]


def brute(values):
    """Depth-first instead of breadth-first: add each value to the running sum for its depth,
    then take the first depth with the largest sum."""
    root = parse(values)
    sums = []
    stack = [(root, 0)]
    while stack:
        node, depth = stack.pop()
        if depth == len(sums):
            sums.append(0)
        sums[depth] += node[0]
        for child in (node[1], node[2]):
            if child is not None:
                stack.append((child, depth + 1))
    return sums.index(max(sums)) + 1


def naive(values):
    """One walk per level: find the height, then for each depth walk down from the root and add
    up the nodes at that depth. Correct, but O(n * h)."""
    root = parse(values)

    def height(node):
        return 0 if node is None else 1 + max(height(node[1]), height(node[2]))

    def level_sum(node, depth):
        if node is None:
            return 0
        if depth == 0:
            return node[0]
        return level_sum(node[1], depth - 1) + level_sum(node[2], depth - 1)

    sums = [level_sum(root, d) for d in range(height(root))]
    return sums.index(max(sums)) + 1


def random_cases(rng: random.Random):
    for n in range(1, 17):
        for _ in range(10):
            yield (random_tree(rng, n, -9, 9),)
    for _ in range(40):
        n = rng.randint(1, 25)
        yield (stick([rng.randint(-5, 5) for _ in range(n)], rng.choice(["L", "R", "LR"])),)
