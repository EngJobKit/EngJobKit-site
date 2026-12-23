**Hint 1.** The height for root `r` is the distance from `r` to its farthest node. A BFS from
every node computes them all, in O(n²) time. Where in the tree do the best roots sit: near the
leaves, or in the middle?

**Hint 2.** A leaf is never a good root (once there are three or more nodes): its only neighbour is
one step closer to everything else. Remove all the leaves at once. What happens to the height of
every node that is left?

**Hint 3.** Every remaining node's height drops by exactly one, because the farthest node from any
node is always a leaf. So the best roots are still the best roots. Keep peeling the tree one layer
of leaves at a time, like Kahn's topological sort: track each node's degree, and a node whose
degree falls to 1 is a leaf of the next layer.

**Hint 4.** Stop when at most two nodes are left: they are the answer. There are never more than
two, because the best roots are the middle node, or the middle two nodes, of the longest path in
the tree. Handle `n <= 2` before peeling.
