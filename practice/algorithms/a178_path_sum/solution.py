class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        # No node, no root-to-leaf path: even a target of 0 can't be met by an empty tree.
        if root is None:
            return False
        # Pass down what is still needed: the rest of the path must add up to the target
        # minus this node's value.
        remaining = targetSum - root.val
        # Only a leaf can end a path, so this is the one place the check happens. A node with
        # one child is not a leaf, even if the sum matches there.
        if root.left is None and root.right is None:
            return remaining == 0
        # Values can be negative, so a sum that overshoots can still come back: no early
        # cut-off. `or` stops as soon as one side finds a path.
        return self.hasPathSum(root.left, remaining) or self.hasPathSum(root.right, remaining)
