from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        seen: list[int] = []
        # Breadth-first search: a queue hands the nodes out level by level, each level left to
        # right, as long as children are queued left before right. An empty tree starts with
        # an empty queue and returns [].
        queue = deque([root] if root else [])
        while queue:
            # Here the queue holds exactly one whole level. Read its size once: the children
            # queued below belong to the next level and wait for the next round.
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                if i == size - 1:
                    # The level's last node is its rightmost: the one seen from the right.
                    seen.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return seen
