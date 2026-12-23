class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        node = root
        # Walk down from the root. The loop stops at the node holding val, or at None when the
        # walk falls off the tree because val isn't there.
        while node is not None and node.val != val:
            # The BST rule: everything in the left subtree is smaller than node.val and
            # everything in the right subtree is larger. So one comparison tells us which side
            # val must be on, and the other subtree is never looked at.
            node = node.left if val < node.val else node.right
        # The node itself, not a copy: its subtree comes along with it.
        return node
