class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        paths: list[list[int]] = []
        path: list[int] = []  # the values from the root down to the current node

        def walk(node: TreeNode | None, remaining: int) -> None:
            """remaining: how much the path from node down to a leaf still has to add up to."""
            if node is None:
                return
            # Choose: extend the shared path with this node.
            path.append(node.val)
            remaining -= node.val
            if node.left is None and node.right is None:
                # Only a leaf ends a root-to-leaf path. Save a copy: `path` keeps changing as
                # the walk goes on, and a saved reference would change with it.
                if remaining == 0:
                    paths.append(path.copy())
            else:
                walk(node.left, remaining)
                walk(node.right, remaining)
            # Undo: take this node off again before returning to the parent, so the parent's
            # other child starts from the parent's path (backtracking).
            path.pop()

        walk(root, targetSum)
        return paths
