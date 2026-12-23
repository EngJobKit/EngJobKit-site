from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        # The best sum starts at minus infinity, not 0: in a tree of negative values every level
        # sums to less than 0, and one of them is still the answer.
        best_sum = float("-inf")
        best_level = 0
        # Breadth-first search with a queue visits the tree level by level (the tree always has
        # at least one node).
        queue = deque([root])
        level = 0
        while queue:
            level += 1  # levels are numbered from 1, the root's
            # At this point the queue holds exactly one whole level. range(len(queue)) is fixed
            # when the loop starts, so the children added below wait for the next round.
            level_sum = 0
            for _ in range(len(queue)):
                node = queue.popleft()
                level_sum += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            # Strictly greater: on a tie the earlier (smaller) level, found first, is kept.
            if level_sum > best_sum:
                best_sum, best_level = level_sum, level
        return best_level
