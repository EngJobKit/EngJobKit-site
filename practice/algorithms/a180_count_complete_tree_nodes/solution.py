class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        # In a complete tree the leftmost path is the longest one and the rightmost path the
        # shortest. Count the nodes on each (levels, not edges).
        left_height = 0
        node = root
        while node is not None:
            left_height += 1
            node = node.left
        right_height = 0
        node = root
        while node is not None:
            right_height += 1
            node = node.right
        # Equal paths mean the last level is full: the tree is perfect, and a perfect tree of
        # h levels has 1 + 2 + 4 + ... + 2^(h-1) = 2^h - 1 nodes. No need to visit them.
        if left_height == right_height:
            return (1 << left_height) - 1
        # Otherwise the last level ends somewhere in the middle. Both subtrees are complete,
        # and at least one of them is perfect (the end of the last level falls inside the
        # other one), so one of these two calls returns after just walking its two paths.
        # Only one branch goes deep: O(log n) calls, each walking O(log n) nodes.
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
