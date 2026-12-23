"""Tests for Balanced Binary Tree. Trees are written in level order with None for a missing
child; the runner builds the TreeNode tree before calling isBalanced.

There is no time-limited test. The plausible slow approach, calling a separate height() at every
node, costs O(n log n) on a balanced tree, because a balanced tree of 5,000 nodes is at most
about 17 levels deep: only about a dozen times the work of the O(n) solution, which no time
limit can separate reliably. The large trees check correctness at scale (balanced ones of 4,000
to 5,000 nodes, and recursion 1,000 levels deep); the explanation says the interviewer still
expects the one-pass solution."""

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


def perfect_nested(levels):
    nodes = [[i % 10, None, None] for i in range(2**levels - 1)]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node[1], node[2] = nodes[2 * i + 1], nodes[2 * i + 2]
    return nodes[0]


def fibonacci_nested(height, values=None):
    """The fewest nodes a balanced tree of this height can have: the left subtree is one level
    taller than the right at every node, the most a balanced tree allows."""
    if height == 0:
        return None
    if values is None:
        values = iter(range(10**6))
    node = [next(values) % 100, None, None]
    node[1] = fibonacci_nested(height - 1, values)
    node[2] = fibonacci_nested(height - 2, values) if height >= 2 else None
    return node


def size_balanced(rng, n, low=-9, high=9):
    """n nodes split as evenly as possible at every node, so it is always height-balanced."""
    if n == 0:
        return None
    left = (n - 1) // 2 + rng.randint(0, (n - 1) % 2)
    value = rng.randint(low, high)
    return [value, size_balanced(rng, left, low, high), size_balanced(rng, n - 1 - left, low, high)]


def last_leaf_extended(root, extra):
    """Hang a chain of `extra` nodes below the last node in level order (a deepest leaf), which
    makes that leaf lopsided as soon as extra >= 2. Changes root in place and returns it."""
    queue, last = deque([root]), root
    while queue:
        last = queue.popleft()
        queue.extend(child for child in last[1:] if child is not None)
    last[1] = chain(extra, "R", 42)[0]
    return root


def random_nested(rng, n, low, high):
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


def add_random_leaf(rng, root):
    """Attach one new leaf in a random free child slot (it may or may not break the balance)."""
    nodes, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        nodes.append(node)
        queue.extend(child for child in node[1:] if child is not None)
    free = [(node, side) for node in nodes for side in (1, 2) if node[side] is None]
    node, side = rng.choice(free)
    node[side] = [rng.randint(-9, 9), None, None]
    return root


SHOWN = [
    {"name": "Example 1", "args": ([5, 3, 8, 1, 4, None, 9, None, 2],), "expect": True},
    {
        "name": "Example 2",
        "args": ([1, 2, 3, 4, None, None, 5, 6, None, None, 7],),
        "expect": False,
    },
    {"name": "Example 3", "args": ([7, 6, None, 5],), "expect": False},
    {"name": "Example 4", "args": ([],), "expect": True},
]

HIDDEN = [
    {"name": "one node", "args": ([0],), "expect": True},
    {"name": "two nodes", "args": ([1, None, 2],), "expect": True},
    {"name": "three nodes in a row", "args": (stick(3, "R"),), "expect": False},
    {"name": "perfect tree, 15 nodes", "args": (list(range(15)),), "expect": True},
    {
        "name": "only the root is lopsided",
        "args": ([1, 2, 3, 4, 5, None, None, 6],),
        "expect": False,
    },
    {
        "name": "two sticks under a level root",
        "args": (level_order([0, chain(3, "L")[0], chain(3, "R")[0]]),),
        "expect": False,
    },
    {
        "name": "missing leaves on the left, still balanced",
        "args": ([1, 2, 3, 4, 5, 6, 7, None, None, None, None, 8, 9, 10, 11],),
        "expect": True,
    },
    {
        "name": "every node's sides differ by exactly one",
        "args": (level_order(fibonacci_nested(8)),),
        "expect": True,
    },
    {
        "name": "one lopsided node at the bottom right",
        "args": (level_order(last_leaf_extended(perfect_nested(5), 2)),),
        "expect": False,
    },
    {
        "name": "negative values and duplicates",
        "args": ([-1, -1, -1, -10000, None, None, 10000],),
        "expect": True,
    },
    {
        "name": "4,180 nodes, the sparsest balanced shape",
        "args": (level_order(fibonacci_nested(17)),),
        "expect": True,
    },
    {
        "name": "5,000 nodes split evenly",
        "args": (level_order(size_balanced(random.Random(165), 5000, -10000, 10000)),),
        "expect": True,
    },
    {
        "name": "4,097 nodes, lopsided only at the last leaf",
        "args": (level_order(last_leaf_extended(perfect_nested(12), 2)),),
        "expect": False,
    },
    {"name": "1,000 levels", "args": (stick(1000, "LLR"),), "expect": False},
    {
        "name": "5,000 nodes, random shape",
        "args": (level_order(random_nested(random.Random(1650), 5000, -10000, 10000)),),
    },
]


def brute(values):
    """Work out every node's height bottom-up (children come after their parent in level
    order, so walk that order backwards), then check the condition at every node."""
    root = parse(values)
    order, queue = [], deque([root] if root else [])
    while queue:
        node = queue.popleft()
        order.append(node)
        queue.extend(child for child in node[1:] if child is not None)
    height = {}

    def h(node):
        return 0 if node is None else height[id(node)]

    for node in reversed(order):
        height[id(node)] = 1 + max(h(node[1]), h(node[2]))
    return all(abs(h(node[1]) - h(node[2])) <= 1 for node in order)


def random_cases(rng: random.Random):
    for n in range(13):
        for _ in range(8):
            yield (level_order(random_nested(rng, n, -9, 9)),)
    for n in range(31):
        yield (level_order(size_balanced(rng, n)),)
        if n:
            yield (level_order(add_random_leaf(rng, size_balanced(rng, n))),)
    for height in range(1, 7):
        for _ in range(4):
            yield (level_order(add_random_leaf(rng, fibonacci_nested(height))),)
