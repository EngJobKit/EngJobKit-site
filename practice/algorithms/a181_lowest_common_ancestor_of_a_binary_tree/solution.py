class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: int, q: int) -> int:
        def find(node: TreeNode | None) -> TreeNode | None:
            """Searches the subtree under node and reports what it found:
            - None if neither p nor q is in it,
            - the node holding p or q if only one of them is in it,
            - their lowest common ancestor if both are."""
            # Stop at a missing child, or at p or q itself. If the other value is below this
            # node, this node is the answer anyway (a node is its own ancestor), so there is
            # no need to look further down.
            if node is None or node.val == p or node.val == q:
                return node
            # Post-order: hear from both subtrees before deciding about this node.
            left = find(node.left)
            right = find(node.right)
            # One value turned up on each side: the paths to p and q split here, so this is
            # the lowest node with both below it.
            if left is not None and right is not None:
                return node
            # Otherwise pass up whatever was found (a node holding p or q, the answer from
            # deeper down, or None). `is not None` matters: a node is never falsy, but a
            # version that returns values instead of nodes would lose a node whose value is 0.
            return left if left is not None else right

        # p and q are both in the tree, so the search from the root returns their ancestor.
        return find(root).val
