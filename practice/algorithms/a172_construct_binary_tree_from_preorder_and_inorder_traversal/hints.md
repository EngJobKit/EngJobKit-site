**Hint 1.** Which value of the whole tree can you name immediately from `preorder`? Once you know
it, find it in `inorder`. What do the values on either side of it tell you?

**Hint 2.** If the root sits at position `mid` of `inorder`, the left subtree has exactly `mid`
values. So in `preorder`, the root is followed by those `mid` values (the left subtree's
pre-order) and then the right subtree's pre-order. Each part is the same problem, smaller.

**Hint 3.** Searching `inorder` for every root and slicing both lists makes this O(n²) on a tall,
thin tree. A dictionary from value to its position in `inorder` replaces the search. Passing the
bounds `lo` and `hi` of a subtree's range in `inorder` replaces the slices.

**Hint 4.** You don't need bounds for `preorder` at all. If you build a node, then its whole left
subtree, then its whole right subtree, you create nodes in pre-order, so the next value to use is
always the next one in `preorder`: keep one index that only moves forward. Build the left subtree
before the right.
