"""Tests for Binary Search Tree Iterator. The constructor's tree is written in level order with
None for a missing child; the runner builds the TreeNode tree before constructing the class.

No test has a time limit. What the question asks for, O(h) memory, can't be measured, and the
usual shortcut, flattening the tree into a list in the constructor, is faster in Python than the
stack. A design that walks from the root for every next() costs O(h) per call, but trees here
stay about 1,000 levels deep at most (a solver's recursive Java or C++ runs out of stack in the
browser beyond a few thousand), which is too shallow for a limit to reject it. The large tests
check correctness, and the explanation covers the memory bound."""

import random
from collections import deque


def level_order(root):
    """Nested [value, left, right] lists to level order, without trailing Nones."""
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


def bst(values):
    """The BST made by inserting `values` in order (distinct), in level order."""
    root = None
    for v in values:
        node = [v, None, None]
        if root is None:
            root = node
            continue
        at = root
        while True:
            side = 1 if v < at[0] else 2
            if at[side] is None:
                at[side] = node
                break
            at = at[side]
    return level_order(root)


def broom(levels, tail):
    """A perfect BST of 2**levels - 1 nodes with a zigzag path of `tail` more nodes hanging
    below its largest leaf: shallow nodes and a long path, so the stack grows and shrinks."""
    n = 2**levels - 1

    def build(lo, hi):  # the perfect BST on values lo..hi, scaled by 2 * tail
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        return [mid * (2 * tail + 2), build(lo, mid - 1), build(mid + 1, hi)]

    root = build(1, n)
    node = root
    while node[2] is not None:
        node = node[2]
    low, high = node[0] + 1, node[0] + 2 * tail + 1  # values above the largest leaf
    for i in range(tail):
        # Alternate right and left children, closing in from both ends of the free range.
        if i % 2 == 0:
            child = [high, None, None]
            node[2] = child
            high -= 1
        else:
            child = [low, None, None]
            node[1] = child
            low += 1
        node = child
    return level_order(root)


def walk(tree, rng, ask=0.4, stop=None):
    """The calls on a BSTIterator over `tree`: next() for every node (or the first `stop`),
    with hasNext() asked now and then, and once more at the end."""
    n = sum(v is not None for v in tree)
    ops = [["BSTIterator", tree]]
    for _ in range(n if stop is None else stop):
        while rng.random() < ask:
            ops.append(["hasNext"])
        ops.append(["next"])
    ops.append(["hasNext"])
    return ops


def stick(n, side):
    """A path of n nodes, each the left (or right) child of the one before."""
    values = list(range(n, 0, -1)) if side == "left" else list(range(1, n + 1))
    return bst(values)


def random_bst(rng, n, top=10**6):
    return bst(rng.sample(range(top + 1), n))


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["BSTIterator", [8, 3, 12, 1, 5, None, 15]],
            ["next"],
            ["next"],
            ["hasNext"],
            ["next"],
            ["next"],
            ["next"],
            ["hasNext"],
            ["next"],
            ["hasNext"],
        ],
        "expect": [None, 1, 3, True, 5, 8, 12, True, 15, False],
    },
    {
        "name": "Example 2",
        "ops": [
            ["BSTIterator", [4, None, 9, 6]],
            ["hasNext"],
            ["next"],
            ["next"],
            ["next"],
            ["hasNext"],
        ],
        "expect": [None, True, 4, 6, 9, False],
    },
]

HIDDEN = [
    {
        "name": "one node",
        "ops": [["BSTIterator", [7]], ["hasNext"], ["next"], ["hasNext"]],
        "expect": [None, True, 7, False],
    },
    {
        "name": "empty tree",
        "ops": [["BSTIterator", []], ["hasNext"], ["hasNext"]],
        "expect": [None, False, False],
    },
    {
        "name": "hasNext many times in a row",
        "ops": [
            ["BSTIterator", [2, 1, 3]],
            ["hasNext"],
            ["hasNext"],
            ["hasNext"],
            ["next"],
            ["hasNext"],
            ["hasNext"],
            ["next"],
            ["next"],
            ["hasNext"],
            ["hasNext"],
        ],
        "expect": [None, True, True, True, 1, True, True, 2, 3, False, False],
    },
    {"name": "only left children", "ops": walk(stick(6, "left"), random.Random(1))},
    {"name": "only right children", "ops": walk(stick(6, "right"), random.Random(2))},
    {"name": "zigzag", "ops": walk(bst([50, 10, 40, 20, 30, 25]), random.Random(3))},
    {
        "name": "perfect tree, 15 nodes",
        "ops": walk(bst([8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 7, 9, 11, 13, 15]), random.Random(4)),
    },
    {
        "name": "values 0 and 1,000,000",
        "ops": [
            ["BSTIterator", [0, None, 1_000_000]],
            ["next"],
            ["hasNext"],
            ["next"],
            ["hasNext"],
        ],
        "expect": [None, 0, True, 1_000_000, False],
    },
    {
        "name": "stopping halfway",
        "ops": walk(random_bst(random.Random(5), 40), random.Random(6), stop=20),
    },
    {"name": "1,000 levels, all left", "ops": walk(stick(1000, "left"), random.Random(7), 0.1)},
    {"name": "a perfect tree with a long tail", "ops": walk(broom(9, 900), random.Random(8), 0.1)},
    {
        "name": "2,000 nodes, random shape",
        "ops": walk(random_bst(random.Random(9), 2000, 99_999), random.Random(10), 0.2),
    },
]


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(0, 12)
        tree = random_bst(rng, n, 30)
        yield walk(tree, rng, 0.5, stop=rng.randint(0, n))


class Brute:
    """Flatten the tree into a sorted list up front (an iterative in-order walk), then hand out
    its values one by one."""

    def __init__(self, root):
        self.values, stack, node = [], [], root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            self.values.append(node.val)
            node = node.right
        self.i = 0

    def next(self):
        self.i += 1
        return self.values[self.i - 1]

    def hasNext(self):
        return self.i < len(self.values)
