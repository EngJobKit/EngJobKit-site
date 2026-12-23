class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def count(node: TreeNode | None, best: int) -> int:
            """Good nodes in node's subtree, where `best` is the largest value on the path from
            the root down to node's parent: the only fact about the path that matters."""
            if node is None:
                return 0
            # Good when nothing above is larger. Equal values count, hence >=.
            good = 1 if node.val >= best else 0
            # The running maximum for the children's paths, which now include this node.
            best = max(best, node.val)
            return good + count(node.left, best) + count(node.right, best)

        # The root has no ancestors. Starting with its own value makes it compare equal, so it
        # is counted, without needing a special case or negative infinity.
        return count(root, root.val)
