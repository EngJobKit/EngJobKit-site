"""Tests for Construct Binary Tree from Inorder and Postorder Traversal. Each case gives the two
traversals of one tree whose values are distinct; the runner writes the returned tree in level
order (None for a missing child) and compares it with the expected tree.

There is no time-limited test. Searching inorder for each root and slicing is O(n * h), but
the scans and copies run inside built-ins, and with trees capped at 1,000 levels (so recursive
Java and C++ solutions don't overflow the browser's stack) no limit separates that from the
O(n) solution in every language. The large trees check correctness at scale."""

import random
from collections import deque

# Test trees are built as nested [value, left, right] lists, then turned into the two
# traversals (the arguments) or into level order (the expected answer).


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


def preorder_of(root):
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        if node is not None:
            out.append(node[0])
            stack.append(node[2])
            stack.append(node[1])
    return out


def inorder_of(root):
    out, stack, node = [], [], root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node[1]
        node = stack.pop()
        out.append(node[0])
        node = node[2]
    return out


def postorder_of(root):
    """Node, right, left in pre-order fashion, then reversed: left, right, node."""
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        if node is not None:
            out.append(node[0])
            stack.append(node[1])
            stack.append(node[2])
    return out[::-1]


def traversals(root):
    return (inorder_of(root), postorder_of(root))


def relabel(root, values):
    """Give the nodes the given values, in pre-order."""
    stack, it = [root], iter(values)
    while stack:
        node = stack.pop()
        if node is not None:
            node[0] = next(it)
            stack.append(node[2])
            stack.append(node[1])
    return root


def size(root):
    return len(preorder_of(root)) if root is not None else 0


def stick(n, turns):
    """A path of n nodes valued 1..n from the top; node i+1 hangs off node i on the side
    turns[i % len(turns)] ('L' or 'R')."""
    root = node = [1, None, None]
    for i in range(1, n):
        child = [i + 1, None, None]
        node[1 if turns[(i - 1) % len(turns)] == "L" else 2] = child
        node = child
    return root


def balanced(n):
    """n nodes, as evenly split as possible at every node (values filled in later)."""
    if n == 0:
        return None
    left = (n - 1) // 2
    return [0, balanced(left), balanced(n - 1 - left)]


def random_shape(rng, n):
    """n nodes in a random shape: each new node takes a random free child slot."""
    if n == 0:
        return None
    root = [0, None, None]
    slots = [(root, 1), (root, 2)]
    for _ in range(n - 1):
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side = slots.pop()
        child = [0, None, None]
        parent[side] = child
        slots += [(child, 1), (child, 2)]
    return root


def distinct(rng, root, low=-3000, high=3000):
    """Fill the tree with distinct random values."""
    return relabel(root, rng.sample(range(low, high + 1), size(root)))


def tall_and_wide(chain, block, seed):
    """`chain` nodes, each the left child of the one before, then a balanced block of `block`
    nodes below the last. Values are 0..n-1 shuffled (small, to keep the JSON short)."""
    root = node = [0, None, None]
    for _ in range(chain - 1):
        node[1] = [0, None, None]
        node = node[1]
    node[1] = balanced(block)
    values = list(range(chain + block))
    random.Random(seed).shuffle(values)
    return relabel(root, values)


SHOWN = [
    {
        "name": "Example 1",
        "args": ([1, 3, 4, 6, 8, 10, 14], [1, 4, 6, 3, 14, 10, 8]),
        "expect": [8, 3, 10, 1, 6, None, 14, None, None, 4],
    },
    {"name": "Example 2", "args": ([1, 2, 3], [3, 2, 1]), "expect": [1, None, 2, None, 3]},
    {"name": "Example 3", "args": ([7], [7]), "expect": [7]},
]

HIDDEN = [
    {"name": "empty tree", "args": ([], []), "expect": []},
    {"name": "one node with value 0", "args": ([0], [0]), "expect": [0]},
    {
        "name": "only left children",
        "args": traversals(stick(5, "L")),
        "expect": [1, 2, None, 3, None, 4, None, 5],
    },
    {
        "name": "only right children",
        "args": traversals(stick(4, "R")),
        "expect": [1, None, 2, None, 3, None, 4],
    },
    {"name": "zigzag", "args": traversals(stick(7, "RL"))},
    {
        "name": "the root is last in inorder",
        "args": ([3, 5, 7, 10], [3, 7, 5, 10]),
        "expect": [10, 5, None, 3, 7],
    },
    {
        "name": "the root is first in inorder",
        "args": ([10, 12, 15, 20], [12, 20, 15, 10]),
        "expect": [10, None, 15, 12, 20],
    },
    {
        "name": "perfect tree, 15 nodes",
        "args": (
            [8, 4, 9, 2, 10, 5, 11, 1, 12, 6, 13, 3, 14, 7, 15],
            [8, 9, 4, 10, 11, 5, 2, 12, 13, 6, 14, 15, 7, 3, 1],
        ),
        "expect": list(range(1, 16)),
    },
    {
        "name": "negative values",
        "args": ([-3000, -300, -20, -1, 7, 0], [-3000, -300, -20, 7, 0, -1]),
        "expect": [-1, -20, 0, -300, None, 7, None, -3000],
    },
    {
        "name": "40 nodes, values in no order",
        "args": traversals(distinct(random.Random(176), random_shape(random.Random(4), 40))),
    },
    {"name": "1,000 levels", "args": traversals(stick(1000, "RRL"))},
    {
        "name": "2,000 nodes, random shape",
        "args": traversals(distinct(random.Random(5), random_shape(random.Random(6), 2000))),
    },
    {
        "name": "a chain of 985 nodes above 2,000 more",
        "args": traversals(tall_and_wide(985, 2000, 176)),
    },
]


def brute(inorder, postorder):
    """The definition, sliced literally: the root is postorder[-1], the values before it in
    inorder are its left subtree, and postorder lists the left subtree first. Searching and
    slicing make it O(n * h)."""

    def build(ino, post):
        if not post:
            return None
        mid = ino.index(post[-1])
        return [post[-1], build(ino[:mid], post[:mid]), build(ino[mid + 1 :], post[mid:-1])]

    return level_order(build(inorder, postorder))


def random_cases(rng: random.Random):
    for n in range(16):
        for _ in range(10):
            yield traversals(distinct(rng, random_shape(rng, n), -50, 50))
    for _ in range(40):
        yield traversals(stick(rng.randint(1, 30), rng.choice(["L", "R", "LR", "LLR", "RRL"])))
