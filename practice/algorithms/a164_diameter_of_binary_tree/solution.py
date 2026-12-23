class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        # The longest path seen so far, in edges. Every path has one highest node where it
        # turns from going up to going down, so we try every node as that turning point.
        best = 0

        def height(node: TreeNode | None) -> int:
            """Return the number of nodes on the longest downward path from `node` (0 for an
            empty subtree), and record the longest path that turns at `node` on the way."""
            nonlocal best
            if node is None:
                return 0
            # Post-order: both subtrees are measured before the node itself.
            left = height(node.left)
            right = height(node.right)
            # The longest path turning here goes `left` edges down the left side and `right`
            # edges down the right side: a subtree of height h is h edges away from `node`.
            best = max(best, left + right)
            # What the parent needs is different: only one side can continue upwards.
            return 1 + max(left, right)

        height(root)
        return best
