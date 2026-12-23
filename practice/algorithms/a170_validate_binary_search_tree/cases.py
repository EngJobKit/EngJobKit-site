"""Tests for Validate Binary Search Tree. Trees are written in level order with None for a missing
child; the runner builds the TreeNode tree before calling isValidBST.

The two time-limited tests are a zigzag chain of 987 nodes with a perfect BST of 8,191 nodes
below it, valid in one and broken in the other by a single leaf that equals the chain's last
node. Checking each node against every value in its subtrees (naive() below) walks each node's
whole subtree, about 8.7 million visits (about 0.7 s); the bounds check visits each node at
most once (a few ms). The input can't grow much more (it is already about 60 KB of JSON and 1,000
levels deep), so the limit is 250 ms rather than 500."""

import random
from collections import deque

INT_MIN, INT_MAX = -(2**31), 2**31 - 1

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


def all_nodes(root):
    out, queue = [], deque([root] if root else [])
    while queue:
        node = queue.popleft()
        out.append(node)
        queue.extend(child for child in node[1:] if child is not None)
    return out


def insert_all(values):
    """A tree built by BST insertion in the order given; an equal value goes right (which makes
    the tree invalid, since equal values are not allowed)."""
    root = None
    for v in values:
        if root is None:
            root = [v, None, None]
            continue
        node = root
        while True:
            side = 1 if v < node[0] else 2
            if node[side] is None:
                node[side] = [v, None, None]
                break
            node = node[side]
    return root


def balanced_bst(lo, hi):
    """A perfect-as-possible BST holding lo..hi-1, built without recursion."""
    root = [None, None, None]
    stack = [(root, lo, hi)]
    while stack:
        node, a, b = stack.pop()
        mid = (a + b) // 2
        node[0] = mid
        if a < mid:
            node[1] = [None, None, None]
            stack.append((node[1], a, mid))
        if mid + 1 < b:
            node[2] = [None, None, None]
            stack.append((node[2], mid + 1, b))
    return root


def zigzag(n):
    """A valid BST that is a single path, turning at every step: 1, n, 2, n - 1, ..."""
    order, lo, hi = [], 1, n
    for i in range(n):
        if i % 2 == 0:
            order.append(lo)
            lo += 1
        else:
            order.append(hi)
            hi -= 1
    return insert_all(order)


def chain_with_bush(chain_len, levels, broken=False):
    """A zigzag chain of chain_len nodes with a perfect BST of 0..2^levels - 2 hanging below
    it. Chain nodes at even positions are smaller than everything below them (values -494 to
    -1 for 987 nodes), the others larger (8,683 down to 8,191). broken=True sets the bush's
    smallest leaf to the last chain node's value: the only rule it breaks is that one bound."""
    size = 2**levels - 1
    lows, highs = (chain_len + 1) // 2, chain_len // 2
    top = node = None
    for i in range(chain_len):
        k = i // 2
        value = -lows + k if i % 2 == 0 else size + highs - 1 - k
        child = [value, None, None]
        if top is None:
            top = child
        else:
            node[2 if (i - 1) % 2 == 0 else 1] = child  # below a low node go right, else left
        node = child
    bush = balanced_bst(0, size)
    node[2 if (chain_len - 1) % 2 == 0 else 1] = bush
    if broken:
        leaf = bush
        while leaf[1] is not None:
            leaf = leaf[1]
        leaf[0] = node[0]
    return level_order(top)


def swapped_zigzag():
    """The deepest node of a valid zigzag gets a value just past a bound set near the root."""
    root = zigzag(1000)
    all_nodes(root)[-1][0] = 1001  # every value must be below 1000, the root's right child
    return level_order(root)


PERFECT = [8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 7, 9, 11, 13, 15]

SHOWN = [
    {"name": "Example 1", "args": ([6, 2, 9, 1, 4, 7, 12],), "expect": True},
    {"name": "Example 2", "args": ([6, 2, 9, 1, 7],), "expect": False},
    {"name": "Example 3", "args": ([7, 3, 10, None, None, 7],), "expect": False},
]

HIDDEN = [
    {"name": "one node", "args": ([0],), "expect": True},
    {
        "name": "the smallest and largest values",
        "args": ([INT_MIN, None, INT_MAX],),
        "expect": True,
    },
    {"name": "the largest value at the root", "args": ([INT_MAX, INT_MIN],), "expect": True},
    {"name": "the smallest value twice", "args": ([INT_MIN, None, INT_MIN],), "expect": False},
    {"name": "a right child equal to its parent", "args": ([1, None, 1],), "expect": False},
    {
        "name": "a grandchild breaks the root's bound",
        "args": ([10, 5, 15, None, None, 6, 20],),
        "expect": False,
    },
    {"name": "perfect BST, 15 nodes", "args": (PERFECT,), "expect": True},
    {
        "name": "two values swapped across the root",
        "args": ([8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 9, 7, 11, 13, 15],),
        "expect": False,
    },
    {"name": "negative values", "args": ([-10, -20, 0, -30, -15, -5, 5],), "expect": True},
    {
        "name": "1,000 levels, each value the right child of the one before",
        "args": (level_order(insert_all(range(-500, 500))),),
        "expect": True,
    },
    {
        "name": "1,000 levels closing in from both sides",
        "args": (level_order(zigzag(1000)),),
        "expect": True,
    },
    {
        "name": "1,000 levels, the deepest value out of range",
        "args": (swapped_zigzag(),),
        "expect": False,
    },
    {
        "name": "3,000 nodes, random shape, large values",
        "args": (
            level_order(insert_all(random.Random(170).sample(range(INT_MIN, INT_MAX), 3000))),
        ),
        "expect": True,
    },
    {
        "name": "a tall chain with a BST below it",
        "args": (chain_with_bush(987, 13),),
        "expect": True,
        "limit_ms": 250,
    },
    {
        "name": "a tall chain, one leaf equal to the chain's last node",
        "args": (chain_with_bush(987, 13, broken=True),),
        "expect": False,
        "limit_ms": 250,
    },
]


def brute(values):
    """A tree is a valid BST exactly when its in-order sequence (left, node, right) is strictly
    increasing. Iterative in-order with a stack."""
    node, stack, previous = parse(values), [], None
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node[1]
        node = stack.pop()
        if previous is not None and node[0] <= previous:
            return False
        previous = node[0]
        node = node[2]
    return True


def naive(values):
    """The definition taken literally: at every node, compare with the largest value in the left
    subtree and the smallest in the right, collecting each subtree's values afresh. Correct,
    but O(n * h)."""
    root = parse(values)

    def collect(node, out):
        if node is not None:
            out.append(node[0])
            collect(node[1], out)
            collect(node[2], out)
        return out

    def valid(node):
        if node is None:
            return True
        if node[1] is not None and max(collect(node[1], [])) >= node[0]:
            return False
        if node[2] is not None and min(collect(node[2], [])) <= node[0]:
            return False
        return valid(node[1]) and valid(node[2])

    return valid(root)


def random_cases(rng: random.Random):
    for _ in range(150):
        values = rng.sample(range(-12, 13), rng.randint(1, 12))
        root = insert_all(values)  # a valid BST
        nodes = all_nodes(root)
        kind = rng.randrange(3)
        if kind == 1 and len(nodes) > 1:  # swap two values: almost always invalid
            a, b = rng.sample(nodes, 2)
            a[0], b[0] = b[0], a[0]
        elif kind == 2:  # nudge one value: valid or not, depending on the room it had
            rng.choice(nodes)[0] += rng.choice([-2, -1, 1, 2])
        yield (level_order(root),)
    for _ in range(40):  # duplicates, inserted to the right: invalid whenever one occurs
        yield (level_order(insert_all(rng.choices(range(-4, 5), k=rng.randint(1, 10)))),)
    for _ in range(30):  # random values in a random BST shape of distinct values
        root = insert_all(rng.sample(range(20), rng.randint(1, 10)))
        for node in all_nodes(root):
            node[0] = rng.randint(-3, 3)
        yield (level_order(root),)
