from collections import Counter, deque
from itertools import pairwise


def check(args, expect, actual):
    """Several trees are right (the successor or the predecessor can replace a deleted node with
    two children, and the shape may change), so accept any binary search tree that holds exactly
    the input's values minus key. A binary tree is a BST exactly when an in-order walk reads its
    values in increasing order."""
    values, key = args
    if not isinstance(actual, list):
        return "Return the root of the tree (or None if it is now empty)."
    # Rebuild the returned tree from its level order: nodes are [value, left, right].
    root = None
    if actual and actual[0] is not None:
        root = [actual[0], None, None]
        queue, i = deque([root]), 1
        while queue and i < len(actual):
            node = queue.popleft()
            for side in (1, 2):
                if i < len(actual) and actual[i] is not None:
                    node[side] = [actual[i], None, None]
                    queue.append(node[side])
                i += 1
    # In-order walk with an explicit stack (the tree can be 1,000 levels deep).
    order, stack, node = [], [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node[1]
        node = stack.pop()
        order.append(node[0])
        node = node[2]

    want = Counter(v for v in values if v is not None and v != key)
    got = Counter(order)
    if key in got and key not in want:
        return f"{key} is still in the tree."
    for v, n in got.items():
        if n > 1:
            return f"The value {v} appears {n} times in the tree."
    for v in want:
        if v not in got:
            return f"The tree lost {v}, which isn't the key."
    for v in got:
        if v not in want:
            return f"The tree has {v}, which wasn't in the input."
    for a, b in pairwise(order):
        if a >= b:
            return (
                f"Not a binary search tree: an in-order walk must read increasing values, but "
                f"{b} comes after {a}."
            )
    return True
