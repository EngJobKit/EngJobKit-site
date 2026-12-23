"""Tests for Diameter of Binary Tree. Trees are written in level order with None for a missing
child; the runner builds the TreeNode tree before calling diameterOfBinaryTree.

The time-limited test is a stick of 987 nodes with a perfect tree of 8,191 nodes hanging below
it. Calling a separate height() at every node (naive() below) walks each node's whole subtree,
which costs the sum of all the depths: about 8.7 million visits (well over a second), while the
one-pass solution visits each of the 9,178 nodes once (a few ms)."""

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
    """A path of n nodes as a nested tree; node i+1 hangs off node i on the side
    turns[i % len(turns)] ('L' or 'R'). Returns (top, bottom)."""
    top = node = [start % 100, None, None]
    for i in range(1, n):
        child = [(start + i) % 100, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return top, node


def stick(n, turns):
    return level_order(chain(n, turns)[0])


def arms(left, right):
    """A root with a straight arm of `left` nodes going left and one of `right` nodes going
    right: the longest path runs from one hand to the other through the root."""
    root = [0, chain(left, "L", 1)[0], chain(right, "R", 50)[0]]
    return level_order(root)


def perfect_nested(levels):
    nodes = [[i % 10, None, None] for i in range(2**levels - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node[1], node[2] = nodes[2 * i + 1], nodes[2 * i + 2]
    return nodes[0]


def lollipop(handle, levels):
    """A zigzag stick of `handle` nodes with a perfect tree of `levels` levels hanging below its
    last node: most nodes are deep, the worst case for recomputing heights at every node."""
    top, bottom = chain(handle, "LR")
    bottom[1] = perfect_nested(levels)
    return level_order(top)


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


def random_tree(rng, n, low=-100, high=100):
    return level_order(random_nested(rng, n, low, high))


def deep_inside_left():
    """The root's left child holds two arms of 4 nodes each (8 edges between their ends), while
    any path through the root has at most 6 edges."""
    inner = [2, chain(4, "L", 3)[0], chain(4, "R", 7)[0]]
    return level_order([1, inner, [11, None, None]])


def deep_inside_right():
    """The longest path (10 edges) bends three levels below the root, on the right; the longest
    path through the root has 9."""
    bend = [5, chain(5, "LR", 10)[0], chain(5, "RL", 20)[0]]
    right = [3, None, [4, bend, None]]
    return level_order([1, [2, None, None], right])


SHOWN = [
    {"name": "Example 1", "args": ([4, 2, 6, 1, 3, None, 7],), "expect": 4},
    {"name": "Example 2", "args": ([1, 2, None, 3, 4, 5, None, None, 6],), "expect": 4},
    {"name": "Example 3", "args": ([9],), "expect": 0},
]

HIDDEN = [
    {"name": "two nodes", "args": ([5, 3],), "expect": 1},
    {"name": "only left children", "args": (stick(5, "L"),), "expect": 4},
    {"name": "zigzag", "args": (stick(7, "LR"),), "expect": 6},
    {"name": "perfect tree, 15 nodes", "args": (list(range(15)),), "expect": 6},
    {"name": "the longest path is inside the left subtree", "args": (deep_inside_left(),)},
    {"name": "the longest path bends deep on the right", "args": (deep_inside_right(),)},
    {"name": "one long arm on each side of the root", "args": (arms(400, 599),), "expect": 999},
    {
        "name": "negative and zero values",
        "args": ([0, -1, -100, None, -5, 100, None, None, None, -7],),
        "expect": 5,
    },
    {"name": "1,000 levels", "args": (stick(1000, "LLR"),), "expect": 999},
    {"name": "5,000 nodes, random shape", "args": (random_tree(random.Random(164), 5000),)},
    {
        "name": "a tall stick with a bushy end",
        "args": (lollipop(987, 13),),
        "expect": 999,
        "limit_ms": 500,
    },
]


def brute(values):
    """Treat the tree as an undirected graph. A breadth-first search from any node ends at one
    end of a longest path, and a second search from there measures it (a classic fact about
    trees, and a different method from the reference)."""
    root = parse(values)
    neighbours = {}
    stack = [root]
    while stack:
        node = stack.pop()
        neighbours.setdefault(id(node), [])
        for child in node[1:]:
            if child is not None:
                neighbours[id(node)].append(id(child))
                neighbours.setdefault(id(child), []).append(id(node))
                stack.append(child)

    def farthest(start):
        dist = {start: 0}
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in neighbours[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    queue.append(v)
        end = max(dist, key=dist.get)
        return end, dist[end]

    end, _ = farthest(id(root))
    return farthest(end)[1]


def naive(values):
    """The direct reading of the hint: at every node, add the heights of its two subtrees, with
    a separate height() that walks the whole subtree each time. Correct, but O(n * h)."""
    root = parse(values)

    def height(node):
        return 0 if node is None else 1 + max(height(node[1]), height(node[2]))

    def best(node):
        if node is None:
            return 0
        return max(height(node[1]) + height(node[2]), best(node[1]), best(node[2]))

    return best(root)


def random_cases(rng: random.Random):
    for n in range(1, 16):
        for _ in range(12):
            yield (random_tree(rng, n, -9, 9),)
    for _ in range(20):
        yield (stick(rng.randint(1, 30), rng.choice(["L", "R", "LR", "LLR", "RRL"])),)
