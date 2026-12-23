from itertools import zip_longest


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        # Walk both trees side by side, one leaf at a time, and stop at the first difference.
        # zip_longest pads the shorter sequence with None, which never equals a leaf value, so
        # two sequences of different lengths compare unequal too.
        pairs = zip_longest(self.leaves(root1), self.leaves(root2))
        return all(a == b for a, b in pairs)

    def leaves(self, root: TreeNode | None):
        """Yields the leaf values from left to right, one at a time. A depth-first walk with an
        explicit stack: it holds at most one path's worth of pending right subtrees, O(h), and
        never recurses, so a tree 1,000 levels deep is no problem."""
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            if node.left is None and node.right is None:
                yield node.val  # a leaf: hand it out, and pause here until the next is wanted
            else:
                # Push the right child first so the left one is popped, and walked, first.
                if node.right:
                    stack.append(node.right)
                if node.left:
                    stack.append(node.left)
