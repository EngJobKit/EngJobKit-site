**Hint 1.** Walk down from the root keeping two things: the values on the path so far, and how
much the rest of the path still has to add up to. Which nodes are allowed to end a path?

**Hint 2.** Only leaves. At a leaf, the path is an answer when the remaining amount is exactly 0.
A node with one child is not a leaf, so don't stop there even if the sum matches. Values can be
negative, so you can't stop early when the sum passes the target either.

**Hint 3.** Copying the whole path into each recursive call works, but copies O(h) values at every
node. Instead, keep one shared list: append the node's value on the way down, recurse into both
children, then pop it on the way back up. This choose, explore, undo rhythm is
[backtracking](#/algo/learn/patterns/backtracking).

**Hint 4.** When a leaf matches, append a *copy* of the shared list to the answer
(`path.copy()` or `path[:]`). Appending the list itself stores a reference to a list that the
walk keeps changing, and every saved path ends up empty.
