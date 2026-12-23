**Hint 1.** Whether a node is good depends only on the values on the path above it, and in fact
only on one number from that path. Which one?

**Hint 2.** A node is good exactly when its value is at least the **largest** value among its
ancestors. Comparing against the whole path each time works, but it is O(n · h).

**Hint 3.** The largest value on the path to a child is easy to get from the one for its parent:
`max(largest above the parent, parent.val)`. So pass it down as you walk, the way a running
maximum is carried along an array.

**Hint 4.** A depth-first walk `visit(node, best)`: count the node if `node.val >= best`, then
visit both children with `max(best, node.val)`. Start at the root with `best = root.val` (or
negative infinity), so the root counts. Use `>=`, not `>`: equal values are good.
