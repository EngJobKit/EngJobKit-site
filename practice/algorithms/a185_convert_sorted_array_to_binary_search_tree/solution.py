class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def build(lo: int, hi: int) -> TreeNode | None:
            """A balanced BST of nums[lo..hi], both ends included."""
            if lo > hi:  # an empty range is an empty subtree
                return None
            # The middle value becomes the root: the values before it (all smaller) form the
            # left subtree and the values after it (all larger) the right one. The two halves
            # differ in size by at most one, which keeps every node balanced.
            mid = (lo + hi) // 2
            node = TreeNode(nums[mid])
            # Pass index bounds instead of slices: nums[:mid] would copy the list at every
            # level, O(n log n) in all, while bounds keep the whole build O(n).
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node

        return build(0, len(nums) - 1)
