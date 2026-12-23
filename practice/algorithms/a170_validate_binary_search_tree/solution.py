import math


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def valid(node: TreeNode | None, low: float, high: float) -> bool:
            """Is node's subtree a BST whose values all lie strictly between low and high?
            The ancestors set the interval: each one we went left under caps it from above,
            each one we went right under raises its floor."""
            if node is None:
                return True  # an empty subtree breaks no rule
            if not low < node.val < high:
                return False  # this value breaks the bound set by some ancestor
            # Going left: everything there must also be smaller than this node. Going right:
            # larger. Each child inherits the other end of the interval unchanged.
            return valid(node.left, low, node.val) and valid(node.right, node.val, high)

        # The root may hold any value. Infinity is a true "no bound": the values themselves
        # can reach -2^31 and 2^31 - 1, so those numbers can't play this role.
        return valid(root, -math.inf, math.inf)
