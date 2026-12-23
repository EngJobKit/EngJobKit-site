**Hint 1.** Post-order visits a node after everything below it. Which value of `postorder` is the
root of the whole tree? Find it in `inorder`: what do the values on either side of it form?

**Hint 2.** If the root sits at position `mid` of `inorder`, the left subtree has `mid` values,
and in `postorder` they come first, followed by the right subtree's values and then the root.
Each part is the same problem, smaller.

**Hint 3.** A dictionary from value to its position in `inorder` replaces searching for each
root, and passing the bounds `lo` and `hi` of a subtree's range in `inorder` replaces slicing.
Without both, a tall, thin tree costs O(n²).

**Hint 4.** Read `postorder` backwards with one index that moves from the end to the start:
backwards, it lists a node, then its whole right subtree, then its whole left subtree. So build
each node's **right** subtree before its left one, and the index always points at the next node
to create.
