class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        """Delete key from the subtree rooted at root and return the subtree's new root (which
        changes when root itself is the node deleted)."""
        if root is None:
            return None  # key isn't in the tree: nothing to delete
        # Search: the BST rule says which side key is on. The recursive call returns that
        # subtree's new root, which we hang back in place of the old one.
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        # Found it. With at most one child, that child (or None, for a leaf) takes the node's
        # place: its whole subtree was on this side of the parent already, so the order holds.
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        else:
            # Two children. The in-order successor, the smallest value in the right subtree,
            # is larger than everything on the left and smaller than the rest of the right, so
            # it can take this node's place. Copy its value here...
            successor = root.right
            while successor.left:
                successor = successor.left
            root.val = successor.val
            # ...then delete it from the right subtree (not from root, which now holds the same
            # value). It has no left child, so that deletion is one of the easy cases above.
            root.right = self.deleteNode(root.right, successor.val)
        return root
