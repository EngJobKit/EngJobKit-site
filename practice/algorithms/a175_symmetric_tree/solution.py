class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        # An empty tree is its own mirror image.
        if root is None:
            return True
        # The tree is symmetric when its left subtree is the mirror image of its right one.
        return self.is_mirror(root.left, root.right)

    def is_mirror(self, a: TreeNode | None, b: TreeNode | None) -> bool:
        """Is the tree at a the mirror image of the tree at b?"""
        # Two empty trees mirror each other; an empty and a non-empty one don't.
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        # The roots must match. Then, because a mirror swaps sides, a's left subtree must
        # mirror b's right subtree (the outer pair) and a's right must mirror b's left (the
        # inner pair). `and` stops at the first mismatch.
        return (
            a.val == b.val and self.is_mirror(a.left, b.right) and self.is_mirror(a.right, b.left)
        )
