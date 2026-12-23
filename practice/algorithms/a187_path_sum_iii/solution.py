class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        # prefix_counts[s] = how many nodes above the one being visited (on its path up to the
        # root) have a running sum, from the root down to them, equal to s. The values below
        # such a node, down to the current one, add up to current - s: a hit exactly when
        # s == current - targetSum.
        # The empty prefix "above the root" has sum 0. It lets a path that starts at the root
        # itself be counted.
        prefix_counts = {0: 1}

        def dfs(node: TreeNode | None, running: int) -> int:
            if node is None:
                return 0
            # The sum of the values from the root down to this node. Python's integers never
            # overflow; in Java or C++ this must be a 64-bit long (sums reach about 10^12).
            running += node.val
            # Paths ending here: one for each earlier prefix that leaves exactly targetSum.
            # Look up before adding this node's own sum, or a target of 0 would count an
            # empty path here.
            found = prefix_counts.get(running - targetSum, 0)
            # Make this node's prefix visible to its descendants, and only to them...
            prefix_counts[running] = prefix_counts.get(running, 0) + 1
            found += dfs(node.left, running) + dfs(node.right, running)
            # ...then take it back on the way out, so the other branches never see it: a path
            # must go straight down, never from one subtree into another. Two ancestors can
            # share a sum, so decrement, and drop the key only when no ancestor has it left
            # (that keeps the map to the current path: O(h) entries).
            prefix_counts[running] -= 1
            if prefix_counts[running] == 0:
                del prefix_counts[running]
            return found

        return dfs(root, 0)
