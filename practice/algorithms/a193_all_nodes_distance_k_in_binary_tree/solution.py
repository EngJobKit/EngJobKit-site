from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def distanceK(self, root: TreeNode | None, target: int, k: int) -> list[int]:
        # A node's neighbours are its two children and its parent, but a TreeNode only links
        # downwards. Step 1 records every node's parent, which turns the tree into an
        # undirected graph, and finds the node holding target on the way.
        parent: dict[TreeNode, TreeNode | None] = {root: None}
        start = root
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node.val == target:
                start = node
            for child in (node.left, node.right):
                if child:
                    parent[child] = node
                    queue.append(child)

        # Step 2: breadth-first search from the target, one ring at a time. After round d,
        # `level` holds exactly the nodes d edges away, so after k rounds it is the answer.
        # `seen` stops the search from walking back the way it came (a child would otherwise
        # step straight back up to its parent).
        seen = {start}
        level = [start]
        for _ in range(k):
            next_level = []
            for node in level:
                for neighbour in (node.left, node.right, parent[node]):
                    if neighbour and neighbour not in seen:
                        seen.add(neighbour)
                        next_level.append(neighbour)
            level = next_level
        return [node.val for node in level]
