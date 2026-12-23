**Hint 1.** Every path has one highest node, where it stops going up and starts going down. If
the highest node is `v`, how long can the path be? Think about how far down it can reach on each
side of `v`.

**Hint 2.** The longest path whose highest node is `v` goes down the left subtree as far as
possible and down the right subtree as far as possible: its length is the height of `v`'s left
subtree plus the height of its right subtree (heights counted in nodes, so an empty subtree has
height 0). The diameter is the largest of these over all nodes, not only the root.

**Hint 3.** Calling a separate `height()` function at every node recomputes the same heights
again and again: O(n²) on a tall tree. Instead, make one recursive function that **returns** the
height of its subtree and, on the way, **records** the best `left + right` it has seen.

**Hint 4.** In a post-order walk, each node gets its children's heights from the recursive calls,
updates `best = max(best, left + right)` and returns `1 + max(left, right)`. Keep the two apart:
the function returns a height, while the answer is the best sum. A single node returns 0 edges.
