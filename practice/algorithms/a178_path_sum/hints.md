**Hint 1.** Suppose the path starts at the root, whose value is `v`. What must the rest of the
path, starting at one of the root's children, add up to?

**Hint 2.** That gives a recursive definition: the tree has a path summing to `t` exactly when
one of the root's subtrees has a path summing to `t - v`. What is the base case, and where
exactly does the check `t == 0` belong?

**Hint 3.** Check only at leaves (both children `None`). If you check at `None` instead, a node
with one child counts its missing side as a finished path, and `[1, 2]` with target 1 wrongly
returns `True`.

**Hint 4.** Don't stop early when the running sum passes the target: values can be negative, so
a later node can bring it back. An empty tree returns `False`, even for target 0.
