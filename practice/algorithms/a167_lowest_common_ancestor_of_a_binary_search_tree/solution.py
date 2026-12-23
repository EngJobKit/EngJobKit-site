class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode | None, p: int, q: int) -> int:
        # Invariant: both p and q are in the subtree of `node`. It holds at the root, and each
        # step below keeps it, so `node` is always a common ancestor; we walk down until it is
        # the lowest one.
        node = root
        while node is not None:
            if p < node.val and q < node.val:
                # Both are smaller, so both are in the left subtree (the BST rule). A node in
                # there is a lower common ancestor than this one.
                node = node.left
            elif p > node.val and q > node.val:
                # Both are larger: both are in the right subtree.
                node = node.right
            else:
                # They split here (one on each side), or one of them is this node. Either
                # way no node below holds both: the left subtree lacks the larger value and
                # the right subtree lacks the smaller one. This is the lowest.
                return node.val
        # Not reached when p and q are both in the tree, as the problem guarantees.
        raise ValueError("p and q must both be in the tree")
