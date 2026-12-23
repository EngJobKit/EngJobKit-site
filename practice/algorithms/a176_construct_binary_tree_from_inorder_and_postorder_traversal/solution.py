class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        # Where each value sits in inorder. The values are distinct, so this answers "where
        # does this root split inorder?" in O(1) instead of a scan.
        position = {value: i for i, value in enumerate(inorder)}
        # Post-order lists the left subtree, then the right subtree, then the node. Read
        # backwards, that is: the node, then its whole right subtree, then its whole left
        # subtree. build() creates nodes in that order, so the next node it needs is always
        # postorder[next_root], with next_root moving from the end towards the start.
        next_root = len(postorder) - 1

        def build(lo: int, hi: int) -> TreeNode | None:
            """Build the subtree made of the values inorder[lo..hi] (inclusive)."""
            nonlocal next_root
            if lo > hi:  # no values left for this subtree: it is empty
                return None
            value = postorder[next_root]
            next_root -= 1
            node = TreeNode(value)
            # In inorder, the root's left subtree is everything before it in the range and
            # its right subtree everything after it.
            mid = position[value]
            # Right first: reading postorder backwards meets the whole right subtree before
            # the left one, so the right subtree must use up its values first.
            node.right = build(mid + 1, hi)
            node.left = build(lo, mid - 1)
            return node

        return build(0, len(inorder) - 1)
