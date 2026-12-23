"""Tests for Path Sum III. Trees are written in level order with None for a missing child; the
runner builds the TreeNode tree before calling pathSum.

Two tests have paths whose true sums are targetSum + 2^32: a Java or C++ solution that keeps its
running sums in a 32-bit int wraps around and counts them. Sums must be 64-bit.

The time-limited test is a "broom": a zigzag stick of 990 nodes above a perfect tree of 16,383
nodes, so most nodes sit about 1,000 levels deep. Any O(n * h) approach does about 17 million
steps there: the double recursion (a walk from every node) takes nearly 2 s, and keeping the
path in a list and summing backwards from each node (naive() below, the faster of the two) about
0.4 s. The prefix-sum walk visits each node once (about 3 ms). The input is already 66 KB, and
the depth can't grow past about 1,000 (Java and C++ recursion), so the limit is 250 ms rather
than 500. An O(n * h) version whose inner loop runs in C (a list of prefix sums and list.count,
about 75 ms) still passes; the explanation says why the hash map is the expected answer."""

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


def chain(values, turns="L"):
    """A path through the given values; node i+1 hangs off node i on the side
    turns[i % len(turns)]."""
    root = node = [values[0], None, None]
    for i, v in enumerate(values[1:]):
        child = [v, None, None]
        node[1 if turns[i % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


def random_tree(rng, n, low, high):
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


def broom(stick_len, levels, seed):
    """A zigzag stick of stick_len nodes with a perfect tree of `levels` levels below it, values
    from -9 to 9."""
    rng = random.Random(seed)
    nodes = [[rng.randint(-9, 9), None, None] for _ in range(stick_len + 2**levels - 1)]
    for i in range(stick_len - 1):
        nodes[i][1 + i % 2] = nodes[i + 1]
    perfect = nodes[stick_len:]
    nodes[stick_len - 1][1] = perfect[0]
    for i, node in enumerate(perfect):
        if 2 * i + 2 < len(perfect):
            node[1], node[2] = perfect[2 * i + 1], perfect[2 * i + 2]
    return level_order(nodes[0])


BIG = 10**9

SHOWN = [
    {"name": "Example 1", "args": ([5, 1, 8, 3, 6, -2, 4], 6), "expect": 3},
    {"name": "Example 2", "args": ([1, -1, None, 1, None, -1], 0), "expect": 4},
    {"name": "Example 3", "args": ([7, 7, None, 7], 14), "expect": 2},
]

HIDDEN = [
    {"name": "empty tree", "args": ([], 0), "expect": 0},
    {"name": "one node, a match", "args": ([-4], -4), "expect": 1},
    {"name": "one node, no match", "args": ([4], -4), "expect": 0},
    {"name": "paths go down, not across", "args": ([1, 2, 3], 6), "expect": 0},
    {"name": "a path can stop above a leaf", "args": ([5, 3, None, 100], 8), "expect": 1},
    {"name": "all zeros: every path matches", "args": ([0, 0, None, 0, None, 0], 0), "expect": 10},
    {"name": "negative target", "args": ([2, -5, 4, -1, 3, -6, None, None, -2], -6)},
    {
        "name": "a sum that is 2^32 more than the target (0)",
        "args": (chain([BIG, BIG, BIG, BIG, 294_967_296]), 0),
        "expect": 0,
    },
    {
        "name": "a sum that is 2^32 more than the target (1000)",
        "args": (chain([BIG, BIG, BIG, BIG, 294_968_296], "LR"), 1000),
        "expect": 0,
    },
    {
        "name": "largest values cancelling out",
        "args": (chain([BIG, -BIG, BIG, -BIG, BIG, -BIG], "RRL"), 0),
        "expect": 9,
    },
    {
        "name": "1,000 levels of 1 and -1",
        "args": (chain([1, -1] * 500, "LLR"), 0),
    },
    {
        "name": "3,000 nodes, random shape",
        "args": (random_tree(random.Random(187), 3000, -5, 5), 3),
    },
    {
        "name": "a long stick above a perfect tree",
        "args": (broom(990, 14, seed=1870), 7),
        "limit_ms": 250,
    },
]


def brute(values, targetSum):
    """Start a walk at every node and count the downward paths from it that sum to targetSum."""
    root = parse(values)

    def from_here(node, need):
        if node is None:
            return 0
        need -= node[0]
        return (need == 0) + from_here(node[1], need) + from_here(node[2], need)

    def everywhere(node):
        if node is None:
            return 0
        return from_here(node, targetSum) + everywhere(node[1]) + everywhere(node[2])

    return everywhere(root)


def naive(values, targetSum):
    """Keep the root-to-node path in a list; at each node, sum backwards from it and count the
    times the sum hits targetSum. O(h) per node, O(n * h) in all."""
    root = parse(values)
    path = []
    count = 0
    stack = [(root, False)] if root else []
    while stack:
        node, leaving = stack.pop()
        if leaving:
            path.pop()
            continue
        path.append(node[0])
        total = 0
        for v in reversed(path):
            total += v
            if total == targetSum:
                count += 1
        stack.append((node, True))
        for child in (node[2], node[1]):
            if child is not None:
                stack.append((child, False))
    return count


def random_cases(rng: random.Random):
    for n in range(0, 16):
        for _ in range(8):
            yield (random_tree(rng, n, -4, 4), rng.randint(-5, 5))
    for _ in range(40):
        yield (random_tree(rng, rng.randint(16, 80), -10, 10), rng.randint(-8, 8))
    for _ in range(20):
        values = [rng.choice([BIG, -BIG, 1, 0]) for _ in range(rng.randint(1, 20))]
        yield (chain(values, rng.choice(["L", "R", "LR"])), rng.choice([0, 1, 1000]))
