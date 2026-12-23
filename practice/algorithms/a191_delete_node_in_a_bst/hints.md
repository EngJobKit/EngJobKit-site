**Hint 1.** Start by finding the node: at each node the BST rule tells you which way `key` lies,
so the search costs O(h). Write the method so that it returns the new root of the subtree it was
given, and hang the result back with `root.left = self.deleteNode(root.left, key)`. Then the
parent's link is fixed for free whatever happens below.

**Hint 2.** When you reach the node: with no children, return `None`; with one child, return that
child, which moves up into the node's place. Why is the tree still a BST?

**Hint 3.** With two children, some other value has to take the node's place. It must be larger
than everything in the left subtree and smaller than everything else in the right subtree. Which
value is that? (Look at the right subtree's smallest value: one step right, then left as far as
you can go.)

**Hint 4.** Copy that value, the in-order successor, into the node, then delete the successor from
the node's *right subtree*. The successor has no left child, so that second deletion is one of the
easy cases. Searching for it from the node itself would find the node again, which now holds the
same value.
