**Hint 1.** The root sits on the mirror line, so it always matches itself. What has to be true
of its left and right subtrees?

**Hint 2.** The left subtree must be the mirror image of the right one. Write a helper
`is_mirror(a, b)` for two trees. Which pairs of nodes does a mirror line them up? (The left
child of `a` faces the **right** child of `b`.)

**Hint 3.** `is_mirror(a, b)` holds when both are `None`, fails when only one is, and otherwise
needs `a.val == b.val`, `is_mirror(a.left, b.right)` and `is_mirror(a.right, b.left)`. It is
[Same Tree](#/algo/problem/a23_same_tree) with the children crossed.

**Hint 4.** Checking that each level's values read the same backwards is not enough (Example 2:
the gaps matter), and neither is an in-order list that reads the same backwards. Without
recursion, a queue of pairs works too: push `(a.left, b.right)` and `(a.right, b.left)` for
every matching pair.
