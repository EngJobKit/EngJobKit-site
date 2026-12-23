class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        # -1 is never a real height, so it can carry the message "this subtree is unbalanced"
        # back up the tree alongside the ordinary heights.
        UNBALANCED = -1

        def height(node: TreeNode | None) -> int:
            """The height of node's subtree, or UNBALANCED if any node in it is lopsided."""
            if node is None:
                return 0  # an empty subtree is balanced and has height 0
            # Post-order: measure both subtrees first, so each node is visited once.
            left = height(node.left)
            if left == UNBALANCED:
                return UNBALANCED  # stop early: the right side can't fix it
            right = height(node.right)
            if right == UNBALANCED:
                return UNBALANCED
            # The check this node is responsible for. Both values are real heights here; had
            # we compared -1 with an empty sibling's 0, the difference of 1 would have passed.
            if abs(left - right) > 1:
                return UNBALANCED
            return 1 + max(left, right)

        return height(root) != UNBALANCED
