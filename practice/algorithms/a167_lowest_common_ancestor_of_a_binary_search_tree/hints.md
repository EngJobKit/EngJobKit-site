**Hint 1.** Without using the ordering at all, you could find the path from the root to `p` and
the path to `q` and take the last node they share. That works for any binary tree. What does
the BST ordering let you skip?

**Hint 2.** Stand at a node and compare `p` and `q` with its value. If both are smaller, where
are they both? If both are larger? In either case, can this node be the lowest common ancestor?

**Hint 3.** The interesting moment is when they stop going the same way: one is smaller and one
is larger, or one of them equals the node's value. Can any node below this one still have both in
its subtree?

**Hint 4.** Walk down from the root: go left while both values are smaller, right while both are
larger, and return the first node where they split or one of them is found. It needs no
recursion and no extra memory: O(h) time and O(1) space. Don't assume `p < q`.
