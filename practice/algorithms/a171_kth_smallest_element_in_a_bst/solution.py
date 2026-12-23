class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        # An in-order walk (left subtree, node, right subtree) of a BST visits the values in
        # increasing order, so the k-th node it visits holds the answer. The explicit stack
        # lets us stop right there instead of finishing the walk.
        stack: list[TreeNode] = []  # nodes whose left side is being visited, deepest on top
        node = root
        while True:
            # Go as far left as possible: the smallest value not yet visited is at the end of
            # this path. Every node passed on the way is visited later, after its left subtree.
            while node is not None:
                stack.append(node)
                node = node.left
            # The top of the stack has no unvisited smaller values left: visit it.
            node = stack.pop()
            k -= 1
            if k == 0:
                return node.val
            # Everything else larger than node and smaller than its ancestors on the stack is in
            # node's right subtree: walk that next, starting again with its leftmost path.
            node = node.right
