"""Tests for Path Sum II. Trees are written in level order with None for a missing child; the
runner builds the TreeNode tree before calling pathSum. The paths may come in any order; each
path lists its values from the root down.

Copying the path at every node instead of backtracking (brute() below) costs O(n * h), but the
copies run at C speed, and the answer itself can hold O(n * h) values, so no time limit separates
it from the solution: the large trees check correctness at scale (and paths 1,000 levels long)."""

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
    """A path through the given values as nested lists; node i+1 hangs off node i on the side
    turns[i % len(turns)]. Returns (root, last node)."""
    root = node = [values[0], None, None]
    for i, value in enumerate(values[1:]):
        child = [value, None, None]
        node[1 if turns[i % len(turns)] == "L" else 2] = child
        node = child
    return root, node


def stick(values, turns):
    return level_order(chain(values, turns)[0])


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


def perfect(levels, value_of):
    """Every level full: in level order that is just 2^levels - 1 values, no gaps."""
    return [value_of(i) for i in range(2**levels - 1)]


def bush_on_a_stem(stem_len, bush_levels, seed):
    """A 900-odd-node stem whose values cancel out (+3, -3, ...), with a perfect tree of small
    random values below it: many long paths that share the stem, few of which match."""
    rng = random.Random(seed)
    stem = [3 if i % 2 == 0 else -3 for i in range(stem_len)]
    root, last = chain(stem, "LR")
    bush = [[rng.randint(-9, 9), None, None] for _ in range(2**bush_levels - 1)]
    for i, b in enumerate(bush):
        if 2 * i + 2 < len(bush):
            b[1], b[2] = bush[2 * i + 1], bush[2 * i + 2]
    last[2] = bush[0]
    return level_order(root)


EXAMPLE = [4, 2, 7, 3, 1, -2, 5, None, None, 2]
STEM = bush_on_a_stem(990, 7, 194)
BIG = random_tree(random.Random(1940), 5000, -3, 3)

SHOWN = [
    {"name": "Example 1", "args": (EXAMPLE, 9), "expect": [[4, 2, 3], [4, 2, 1, 2], [4, 7, -2]]},
    {"name": "Example 2", "args": ([5, 3, 1, None, None, 4], 6), "expect": []},
    {"name": "Example 3", "args": ([], 0), "expect": []},
]

HIDDEN = [
    {"name": "one node that matches", "args": ([-7], -7), "expect": [[-7]]},
    {"name": "one node that doesn't", "args": ([7], -7), "expect": []},
    {"name": "a node with one child is not a leaf", "args": ([1, 2], 1), "expect": []},
    {
        "name": "two paths with the same values both count",
        "args": ([1, 2, 2], 3),
        "expect": [[1, 2], [1, 2]],
    },
    {
        "name": "zeros: every path sums to 0",
        "args": ([0, 0, 0, 0, None, None, 0, None, 0], 0),
        "expect": [[0, 0, 0, 0], [0, 0, 0]],
    },
    {"name": "negative values and target", "args": ([-2, 5, -3, -4, None, 1, -6], -11)},
    {"name": "every path in a perfect tree matches", "args": (perfect(5, lambda i: 1), 5)},
    {
        "name": "the target is passed on the way to a leaf",
        "args": ([10, -5, 2, 5, -5, None, None, None, 1, 1], 10),
    },
    {
        "name": "1,000 levels, the whole path matches",
        "args": (
            stick([i % 7 - 3 for i in range(1000)], "LLR"),
            sum(i % 7 - 3 for i in range(1000)),
        ),
    },
    {"name": "1,000 levels, no match", "args": (stick([1] * 1000, "RL"), 999), "expect": []},
    {"name": "a perfect tree below a long stem", "args": (STEM, 10)},
    {"name": "5,000 nodes, random shape", "args": (BIG, 4)},
]


def brute(values, target):
    """Write down every root-to-leaf path in full (copying it at every node), then keep the
    ones that add up to the target."""
    root = parse(values)
    out = []
    stack = [(root, [root[0]])] if root else []
    while stack:
        node, path = stack.pop()
        if node[1] is None and node[2] is None and sum(path) == target:
            out.append(path)
        for child in (node[1], node[2]):
            if child is not None:
                stack.append((child, path + [child[0]]))
    return out


def random_cases(rng: random.Random):
    for n in range(0, 16):
        for _ in range(12):
            values = random_tree(rng, n, -4, 4)
            if values and rng.random() < 0.6:
                # aim at a real path sum: the sum of a random root-to-leaf path
                node, total = parse(values), 0
                while node:
                    total += node[0]
                    children = [c for c in (node[1], node[2]) if c]
                    node = rng.choice(children) if children else None
                yield (values, total)
            else:
                yield (values, rng.randint(-8, 8))
