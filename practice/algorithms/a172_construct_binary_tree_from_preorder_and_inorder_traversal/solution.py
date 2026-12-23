class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        # Where each value sits in inorder. The values are distinct, so this answers "where
        # does this root split inorder?" in O(1) instead of a scan.
        position = {value: i for i, value in enumerate(inorder)}
        # Pre-order lists a node, then its whole left subtree, then its whole right subtree.
        # build() creates nodes in exactly that order, so the next node it needs is always
        # the next value of preorder: one cursor replaces slicing the list.
        next_root = 0

        def build(lo: int, hi: int) -> TreeNode | None:
            """Build the subtree made of the values inorder[lo..hi] (inclusive)."""
            nonlocal next_root
            if lo > hi:  # no values left for this subtree: it is empty
                return None
            value = preorder[next_root]
            next_root += 1
            node = TreeNode(value)
            # In inorder, the root's left subtree is everything before it in the range and
            # its right subtree everything after it.
            mid = position[value]
            # Left first: pre-order lists the whole left subtree before the right one, so
            # building the left subtree uses up exactly its values from preorder.
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node

        return build(0, len(inorder) - 1)
