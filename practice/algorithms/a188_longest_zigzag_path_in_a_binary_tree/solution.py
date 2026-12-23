class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        best = 0

        def walk(node: TreeNode) -> tuple[int, int]:
            """Return (go_left, go_right) for node: the length of the longest zigzag that starts
            at node with a step to the left, and the longest that starts with a step to the
            right. Each is 0 when that child is missing."""
            nonlocal best
            go_left = go_right = 0
            # Post-order: a node's answer is built from its children's, so they come first.
            if node.left:
                # Stepping left to the child, the path must continue to the right from there:
                # the child's go_right is exactly the best way to carry on.
                _, child_right = walk(node.left)
                go_left = 1 + child_right
            if node.right:
                child_left, _ = walk(node.right)
                go_right = 1 + child_left
            # Every zigzag starts at some node, with a step one way or the other, so the
            # answer is the largest of these two values over all nodes.
            best = max(best, go_left, go_right)
            return go_left, go_right

        if root:
            walk(root)
        return best
