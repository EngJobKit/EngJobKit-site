from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        averages: list[float] = []
        # Breadth-first search: a queue hands nodes back in the order they went in, so taking
        # nodes from the front and adding their children at the back visits the tree level by
        # level.
        queue = deque([root] if root else [])
        while queue:
            # At the start of each round the queue holds exactly one whole level. Read its
            # size once: the children added below belong to the next round.
            count = len(queue)
            total = 0
            for _ in range(count):
                node = queue.popleft()
                total += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            # Python's integers never overflow, so the sum is exact even when a level holds
            # thousands of values near 2^31. (In Java or C++, keep it in a long or a double.)
            averages.append(total / count)  # / is true division: 9 / 2 is 4.5
        return averages
