from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        levels: list[list[int]] = []
        # Plain breadth-first search, level by level. The zigzag is applied to each level's
        # values afterwards; the order in which nodes are queued never changes, which keeps
        # the traversal itself simple and always correct.
        queue = deque([root] if root else [])
        while queue:
            # The queue holds exactly one whole level here. range(len(queue)) is fixed when the
            # loop starts, so the children added below wait for the next round.
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            # Levels 0, 2, 4, ... read left to right; levels 1, 3, 5, ... right to left.
            # len(levels) is the index of the level being added. Reversing costs O(level size),
            # so all the reversals together cost O(n).
            if len(levels) % 2 == 1:
                level.reverse()
            levels.append(level)
        return levels
