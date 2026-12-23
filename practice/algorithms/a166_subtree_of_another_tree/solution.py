class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        # A copy of subRoot could start at any node of root, so try them all: this node, then
        # every node of the left subtree, then every node of the right subtree.
        if root is None:
            return False  # ran off the tree without a match (subRoot is never empty)
        if self.same(root, subRoot):
            return True
        # `or` stops at the first side that finds a match.
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def same(self, a: TreeNode | None, b: TreeNode | None) -> bool:
        """Are the trees at a and b identical? A lockstep walk that stops at the first
        difference (the Same Tree problem)."""
        if a is None and b is None:
            return True  # both ended here: the shapes agree
        if a is None or b is None or a.val != b.val:
            return False  # one ended early, or the values differ
        return self.same(a.left, b.left) and self.same(a.right, b.right)
