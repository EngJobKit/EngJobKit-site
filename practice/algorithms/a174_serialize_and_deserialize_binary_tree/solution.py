class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def serialize(self, root: TreeNode | None) -> str:
        """Write the tree as its pre-order values, with '#' for every missing child, separated
        by commas: [6, -3, 10, None, 7, 9] becomes '6,-3,#,7,#,#,10,9,#,#,#'."""
        tokens: list[str] = []

        def write(node: TreeNode | None) -> None:
            if node is None:
                # The marker is what pins down the shape: without it, [1, 2] and [1, None, 2]
                # would both be written '1,2'.
                tokens.append("#")
                return
            tokens.append(str(node.val))  # a node first, then its left and right subtrees
            write(node.left)
            write(node.right)

        write(root)
        # One join at the end. Adding to a string inside the recursion can copy the string
        # built so far at every step.
        return ",".join(tokens)

    def deserialize(self, data: str) -> TreeNode | None:
        """Rebuild the tree by reading the tokens in the order serialize() wrote them."""
        # The separator keeps multi-digit and negative values apart: '-3' and '10' stay whole.
        tokens = iter(data.split(","))

        def read() -> TreeNode | None:
            # Each call consumes exactly one subtree's tokens: the subtree's root, then its
            # whole left subtree, then its whole right subtree (or a single '#').
            token = next(tokens)
            if token == "#":
                return None
            node = TreeNode(int(token))
            node.left = read()  # pre-order wrote the left subtree first...
            node.right = read()  # ...so it is read first, and the right one after it
            return node

        return read()

    def roundTrip(self, root: TreeNode | None) -> TreeNode | None:
        # What the tests call. They can only check that the tree comes back unchanged; the two
        # methods above are the real answer.
        return self.deserialize(self.serialize(root))
