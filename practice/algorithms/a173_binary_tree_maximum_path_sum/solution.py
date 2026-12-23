class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        # Any single node is a path, so the answer is at least the root's value. Starting at 0
        # instead would be wrong when every value is negative.
        best = root.val

        def gain(node: TreeNode | None) -> int:
            """The largest sum of a path that starts at node and only goes down (it may be
            node alone). As a side effect, update best with the best path whose highest node
            is node."""
            nonlocal best
            if node is None:
                return 0
            # Post-order: the children report first. A branch whose best downward sum is
            # negative would only lower the total, so leave it out by counting it as 0.
            left = max(gain(node.left), 0)
            right = max(gain(node.right), 0)
            # The best path that has node as its highest point comes up one side, through
            # node, and goes down the other. Every path has exactly one highest node, so
            # checking this at every node checks every path.
            best = max(best, node.val + left + right)
            # The parent can extend only one side: a path can't fork, so it can't use both.
            return node.val + max(left, right)

        gain(root)
        return best
