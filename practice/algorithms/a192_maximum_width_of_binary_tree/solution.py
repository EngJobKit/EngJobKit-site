class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        # Number the positions on each level as if the tree were complete, the way a heap is
        # stored in an array: the children of position p are 2p and 2p + 1. A level's width is
        # then its last position minus its first, plus one, however many gaps lie between.
        best = 0
        level = [(root, 0)]  # (node, position), left to right; the tree has at least one node
        while level:
            first = level[0][1]
            last = level[-1][1]
            best = max(best, last - first + 1)
            next_level = []
            for node, pos in level:
                # Positions double on every level, so after 1,000 levels they would have about
                # 300 digits. Only differences within a level matter, so renumber each level to
                # start at 0: the numbers stay below twice the width.
                pos -= first
                if node.left:
                    next_level.append((node.left, 2 * pos))
                if node.right:
                    next_level.append((node.right, 2 * pos + 1))
            level = next_level
        return best
