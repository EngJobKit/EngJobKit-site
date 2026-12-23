class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def walk(node: TreeNode | None, number: int) -> int:
            """The sum of the numbers on the root-to-leaf paths through node, where `number`
            is the value of the digits from the root down to node's parent."""
            if node is None:  # a missing child ends no path, so it adds nothing
                return 0
            # Appending a digit shifts the number one place left and adds the digit:
            # 20 followed by 3 is 20 * 10 + 3 = 203. No strings needed.
            number = number * 10 + node.val
            # Only a leaf ends a path, so only a leaf contributes its number. A node with one
            # child is not a leaf: its number is just a prefix of a longer one.
            if node.left is None and node.right is None:
                return number
            # Each child continues the number; the totals of the two sides add up.
            return walk(node.left, number) + walk(node.right, number)

        return walk(root, 0)
