from collections import deque


def check(args, expect, actual):
    """Many trees are right, so check the two rules instead of comparing with the reference's
    tree: an in-order walk must give back nums (so it is a BST holding exactly those values),
    and at every node the two subtrees' heights differ by at most one. `actual` is the returned
    tree in level order, with None for a missing child."""
    (nums,) = args
    if not isinstance(actual, list):
        return f"Return the root of a tree, not {type(actual).__name__}."

    # Rebuild the tree as arrays: vals[i], and left[i] and right[i] as indices (-1 for none).
    vals, left, right = [], [], []
    if actual and actual[0] is not None:
        vals.append(actual[0])
        left.append(-1)
        right.append(-1)
        queue, i = deque([0]), 1
        while queue and i < len(actual):
            node = queue.popleft()
            for side in (left, right):
                if i < len(actual) and actual[i] is not None:
                    vals.append(actual[i])
                    left.append(-1)
                    right.append(-1)
                    side[node] = len(vals) - 1
                    queue.append(len(vals) - 1)
                i += 1

    # In-order walk with an explicit stack (a wrong answer can be very deep).
    order, stack, node = [], [], 0 if vals else -1
    while stack or node != -1:
        while node != -1:
            stack.append(node)
            node = left[node]
        node = stack.pop()
        order.append(vals[node])
        node = right[node]
    if len(order) != len(nums):
        return f"The tree has {len(order)} nodes, but nums has {len(nums)} values."
    for k, (want, got) in enumerate(zip(nums, order, strict=True)):
        if want != got:
            return (
                f"An in-order walk of a BST built from nums gives nums back, but this tree's "
                f"value number {k} in in-order is {got!r}, not {want}."
            )

    # Heights, children first: in level order a child always comes after its parent.
    height = [0] * len(vals)
    for v in range(len(vals) - 1, -1, -1):
        hl = height[left[v]] if left[v] != -1 else 0
        hr = height[right[v]] if right[v] != -1 else 0
        if abs(hl - hr) > 1:
            return (
                f"The tree is not height-balanced: below {vals[v]}, the left subtree has height "
                f"{hl} and the right subtree has height {hr}."
            )
        height[v] = 1 + max(hl, hr)
    return True
