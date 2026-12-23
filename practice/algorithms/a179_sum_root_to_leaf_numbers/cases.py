"""Tests for Sum Root to Leaf Numbers. Trees are written in level order with None for a missing
child; the runner builds the TreeNode tree before calling sumNumbers.

Trees are at most 10 levels deep and every answer fits in a signed 32-bit integer, so a Java or
C++ `int` is enough. With at most 1,000 nodes there is no time-limited test."""

import random
from collections import deque

INT_MAX = 2**31 - 1

# Test trees are built as nested [digit, left, right] lists, then written in level order.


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
    """Level order back to nested [digit, left, right] lists (None for an empty tree)."""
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


def leaf_strings(root):
    """The digits of every root-to-leaf path, as strings."""
    out, stack = [], [(root, "")]
    while stack:
        node, above = stack.pop()
        digits = above + str(node[0])
        if node[1] is None and node[2] is None:
            out.append(digits)
        for child in (node[1], node[2]):
            if child is not None:
                stack.append((child, digits))
    return out


def total(root):
    return sum(int(s) for s in leaf_strings(root))


def stick(digits, turns="L"):
    """A path through the given digits, top to bottom."""
    root = node = [digits[0], None, None]
    for i, d in enumerate(digits[1:]):
        child = [d, None, None]
        node[1 if turns[i % len(turns)] == "L" else 2] = child
        node = child
    return root


def random_tree(rng, n, levels=10):
    """n nodes in a random shape at most `levels` deep, with random digits, then shallow digits
    set to 0 until the answer fits in 32 bits."""
    root = [rng.randint(0, 9), None, None]
    slots = [(root, 1, 2), (root, 2, 2)]  # (parent, side, depth of the child)
    for _ in range(n - 1):
        k = rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side, depth = slots.pop()
        child = [rng.randint(0, 9), None, None]
        parent[side] = child
        if depth < levels:
            slots += [(child, 1, depth + 1), (child, 2, depth + 1)]
    return fit(root)


def fit(root):
    """Zero the shallowest non-zero digits until the sum fits in a signed 32-bit integer."""
    queue = deque([root])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        queue.extend(c for c in (node[1], node[2]) if c is not None)
    for node in order:
        if total(root) <= INT_MAX:
            break
        node[0] = 0
    return root


def perfect(levels, rng, zero_levels):
    """A perfect tree whose top `zero_levels` levels are 0 and the rest random digits."""
    values = []
    for depth in range(levels):
        values += [0 if depth < zero_levels else rng.randint(0, 9) for _ in range(2**depth)]
    return values


SHOWN = [
    {"name": "Example 1", "args": ([7, 2, 5],), "expect": 147},
    {"name": "Example 2", "args": ([2, 0, 4, 3, None, None, 8],), "expect": 451},
    {"name": "Example 3", "args": ([0, 1],), "expect": 1},
]

HIDDEN = [
    {"name": "one node", "args": ([5],), "expect": 5},
    {"name": "one node holding 0", "args": ([0],), "expect": 0},
    {"name": "leading zeros", "args": ([0, 0, 3],), "expect": 3},
    {"name": "a node with one child is not a leaf", "args": ([1, 2],), "expect": 12},
    {"name": "only right children", "args": ([4, None, 0, None, 7],), "expect": 407},
    {
        "name": "ten levels, one path",
        "args": (level_order(stick([1, 2, 3, 4, 5, 6, 7, 8, 9, 0], "LR")),),
        "expect": 1234567890,
    },
    {
        "name": "the answer is exactly 2^31 - 1",
        "args": (level_order(stick([2, 1, 4, 7, 4, 8, 3, 6, 4, 7], "RRL")),),
        "expect": INT_MAX,
    },
    {"name": "every digit 0", "args": ([0] * 31,), "expect": 0},
    {
        "name": "leaves at different depths",
        "args": ([9, 8, 7, 6, None, 5, 4, None, 3, 2],),
        "expect": 9863 + 9752 + 974,
    },
    {
        "name": "perfect tree of 10 levels, zeros on top",
        "args": (perfect(10, random.Random(179), 4),),
    },
    {"name": "300 nodes, random shape", "args": (level_order(random_tree(random.Random(1), 300)),)},
    {
        "name": "1,000 nodes, 10 levels",
        "args": (level_order(random_tree(random.Random(2), 1000)),),
    },
]


def brute(values):
    """Write each root-to-leaf path out as a string of digits, read it as a number, add them."""
    return total(parse(values))


def random_cases(rng: random.Random):
    for n in range(1, 16):
        for _ in range(12):
            yield (level_order(random_tree(rng, n)),)
    for _ in range(20):
        digits = [rng.randint(0, 9) for _ in range(rng.randint(1, 9))]
        yield (level_order(stick(digits, rng.choice(["L", "R", "LR"]))),)
