"""Tests for Binary Tree Maximum Path Sum. Trees are written in level order with None for a
missing child; the runner builds the TreeNode tree before calling maxPathSum.

The time-limited test is a chain of 985 left children with a balanced block of 10,000 nodes
below it (1,000 levels). Trying every node as the top of the path and walking its subtrees
again each time costs about 985 x 10,000 visits there; one post-order pass costs 11,000."""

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


def stick(rng, n, turns, low=-1000, high=1000):
    """A path of n random values; node i+1 hangs off node i on the side turns[i % len(turns)]."""
    root = node = [rng.randint(low, high), None, None]
    for i in range(1, n):
        child = [rng.randint(low, high), None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return level_order(root)


def random_tree(rng, n, low=-1000, high=1000):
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
    return level_order(root)


def tall_and_wide(chain, block, seed):
    """`chain` nodes, each the left child of the one before, then a balanced block of `block`
    nodes below the last, all with random values."""
    rng = random.Random(seed)

    def balanced(n):
        if n == 0:
            return None
        left = (n - 1) // 2
        return [rng.randint(-1000, 1000), balanced(left), balanced(n - 1 - left)]

    root = node = [rng.randint(-1000, 1000), None, None]
    for _ in range(chain - 1):
        node[1] = [rng.randint(-1000, 1000), None, None]
        node = node[1]
    node[1] = balanced(block)
    return level_order(root)


SHOWN = [
    {"name": "Example 1", "args": ([4, 2, 7, None, None, -3, 5],), "expect": 18},
    {"name": "Example 2", "args": ([-5, 6, -2, 3, 8],), "expect": 17},
    {"name": "Example 3", "args": ([-4, -7, -2],), "expect": -2},
]

HIDDEN = [
    {"name": "one positive node", "args": ([9],), "expect": 9},
    {"name": "one negative node", "args": ([-1000],), "expect": -1000},
    {"name": "every value negative", "args": ([-3, -1, -8, -5],), "expect": -1},
    {"name": "zero beats the negatives", "args": ([0, -4, -6],), "expect": 0},
    {"name": "a negative root between two strong subtrees", "args": ([-1, 10, 10],), "expect": 19},
    {"name": "worth crossing a negative node", "args": ([5, -2, None, 20],), "expect": 23},
    {"name": "not worth crossing a negative node", "args": ([5, -10, None, 20],), "expect": 20},
    {"name": "the best path goes straight down", "args": ([10, 5, -20, 3],), "expect": 18},
    {
        "name": "perfect tree of 1000s, 10 levels",
        "args": ([1000] * 1023,),
        "expect": 19000,
    },
    {"name": "1,000 levels, mixed values", "args": (stick(random.Random(173), 1000, "LLRR"),)},
    {"name": "1,000 nodes, random shape", "args": (random_tree(random.Random(7), 1000),)},
    {
        "name": "a chain of 985 nodes above 10,000 more",
        "args": (tall_and_wide(985, 10_000, 173),),
        "limit_ms": 150,
    },
]


def brute(values):
    """A path is the unique route between two nodes (possibly the same one). Treat the tree as
    an undirected graph and, from every node, walk to every other node keeping the sum. O(n^2)."""
    root = parse(values)
    nodes, neighbours, stack = [], {}, [(root, None)]
    while stack:
        node, parent = stack.pop()
        nodes.append(node)
        neighbours[id(node)] = [parent] if parent else []
        for child in (node[1], node[2]):
            if child is not None:
                neighbours[id(node)].append(child)
                stack.append((child, node))
    best = None
    for start in nodes:
        walk = [(start, None, start[0])]
        while walk:
            node, came_from, total = walk.pop()
            best = total if best is None else max(best, total)
            for nxt in neighbours[id(node)]:
                if nxt is not came_from:
                    walk.append((nxt, node, total + nxt[0]))
    return best


def naive(values):
    """The plausible slow solution: every path has one highest node, so try each node as the top
    and compute the best way down each side with a fresh walk. O(n * h)."""
    root = parse(values)

    def down(node):
        """The best sum of a path that starts at node and goes down (0 for no node)."""
        if node is None:
            return 0
        return node[0] + max(0, down(node[1]), down(node[2]))

    best, stack = root[0], [root]
    while stack:
        node = stack.pop()
        best = max(best, node[0] + max(0, down(node[1])) + max(0, down(node[2])))
        stack.extend(child for child in (node[1], node[2]) if child is not None)
    return best


def random_cases(rng: random.Random):
    for n in range(1, 16):
        for _ in range(12):
            yield (random_tree(rng, n, -20, 20),)
    for _ in range(20):
        yield (stick(rng, rng.randint(1, 25), rng.choice(["L", "R", "LR", "RRL"]), -20, 20),)
