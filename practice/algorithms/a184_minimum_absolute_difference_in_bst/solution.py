class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def getMinimumDifference(self, root: TreeNode | None) -> int:
        # An in-order walk (left subtree, node, right subtree) visits a BST's values in sorted
        # order. In a sorted list the closest pair is always two neighbours, so it is enough
        # to compare each value with the one visited just before it.
        best = float("inf")
        prev = None  # the previous value in sorted order; None until the first one

        def inorder(node: TreeNode | None) -> None:
            nonlocal best, prev
            if node is None:
                return
            inorder(node.left)  # everything smaller than node.val comes first
            # `is not None`, not truthiness: a previous value of 0 is a real value.
            if prev is not None:
                best = min(best, node.val - prev)  # sorted, so never negative
            prev = node.val
            inorder(node.right)  # then everything larger

        inorder(root)
        return best
