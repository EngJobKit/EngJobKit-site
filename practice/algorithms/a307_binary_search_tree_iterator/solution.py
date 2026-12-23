class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BSTIterator:
    def __init__(self, root: TreeNode | None) -> None:
        # An in-order walk of a BST visits the values in increasing order. This class does
        # that walk one step at a time, keeping its own stack instead of the call stack.
        # The stack holds the nodes not yet returned whose left subtrees are done, and the
        # top is always the smallest of them. It never holds more than one path from the
        # root, so its size is at most the height of the tree.
        self.stack: list[TreeNode] = []
        self._push_left(root)

    def _push_left(self, node: TreeNode | None) -> None:
        # Walk down the left edge of a subtree. Its last node is the subtree's smallest value,
        # and every node above it comes right after the subtree on its left.
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()  # the smallest value not yet returned
        # What comes after a node is its right subtree, smallest first: push that subtree's
        # left edge. With no right subtree, the next value is already on the stack: the
        # nearest ancestor whose left subtree this node was in.
        self._push_left(node.right)
        return node.val

    def hasNext(self) -> bool:
        # Every node not yet returned is on the stack or below a node on the stack, so an
        # empty stack means the walk is over. hasNext only looks; it doesn't move the walk.
        return bool(self.stack)
