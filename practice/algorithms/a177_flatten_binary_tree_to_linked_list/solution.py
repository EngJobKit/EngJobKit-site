class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        # Walk down the chain of right children, removing one left subtree at each node that
        # has one. Each step keeps the tree's pre-order exactly the same, so when no left
        # children remain, the chain of right children is the pre-order.
        node = root
        while node is not None:
            if node.left is not None:
                # Find the left subtree's rightmost node: follow right children from
                # node.left until there are none.
                last = node.left
                while last.right is not None:
                    last = last.right
                # `last` has no right child, so whatever hangs there comes after everything
                # else in the left subtree in pre-order. Hang node's right subtree there: in
                # pre-order it came right after the left subtree, and it still does.
                last.right = node.right
                # Now the left subtree can move over to the right. Clear left, or the old
                # left child would be reachable twice.
                node.right = node.left
                node.left = None
            # node has no left child now, so node.right is the next node in pre-order.
            node = node.right
