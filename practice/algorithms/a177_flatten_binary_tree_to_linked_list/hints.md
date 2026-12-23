**Hint 1.** The simplest correct approach: do a pre-order traversal into a list of nodes, then
link each node's `right` to the next one and set every `left` to `None`. That is O(n) time but
O(n) extra space. Where does that much memory go, and can the tree itself hold the information?

**Hint 2.** Look at one node with a left subtree. In pre-order, the node comes first, then the
whole left subtree, then the whole right subtree. Which node of the left subtree comes last
in its pre-order, and which pointer of that node is free?

**Hint 3.** The left subtree's rightmost node (follow `right` from `node.left` until it is `None`)
has no right child, so hanging something there puts it after everything else in the left
subtree. Hang `node.right` there, move `node.left` over to `node.right`, and clear `node.left`.
The pre-order hasn't changed, and `node` no longer has a left child.

**Hint 4.** Repeat that at `node.right`, then the next, until you run off the end. Each node is
passed over by at most one of those rightmost searches, so the whole thing is O(n) time and O(1)
extra space. Flattening both subtrees recursively and then walking to the end of the left one
re-walks the same nodes: O(n²) on a tall tree.
