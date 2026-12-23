**Hint 1.** Every zigzag path starts at some node, with a first step either to the left or to the
right. If you knew, for every node, the longest zigzag that starts there going left and the
longest that starts there going right, the answer would be the largest of those numbers.

**Hint 2.** A zigzag that starts at `node` by stepping left lands on `node.left`, and from there it
must step right. So the longest one is 1 plus the longest zigzag that starts at `node.left` going
right. The same holds the other way round.

**Hint 3.** Have a recursive function return a pair `(go_left, go_right)` for each node, computed
from its children's pairs (post-order): `go_left = 1 + left_child.go_right` if there is a left
child, else 0, and the mirror image for `go_right`. Keep the largest value seen at any node. That
visits each node once: O(n).

**Hint 4.** Watch the details: the length counts steps (edges), not nodes; the best path need not
start at the root; and a node with only straight-line descendants still gives 1, because a single
step is a zigzag. A tree where every node has only a left child has answer 1.
