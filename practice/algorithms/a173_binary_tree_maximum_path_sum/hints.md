**Hint 1.** Every path has exactly one highest node: the one closest to the root. If you knew,
for each node, the best path whose highest node is that node, the answer would be the largest of
those. What does such a path look like?

**Hint 2.** A path whose highest node is `x` goes down from `x` into the left subtree, into the
right subtree, both, or neither. So you need, for each child, the best sum of a path that starts
at that child and only goes **down**. If that sum is negative, leave that side out.

**Hint 3.** Computing "best downward sum" from scratch for every node walks the same subtrees over
and over: O(n²) on a tall tree. Compute it bottom-up instead (post-order): a node's best downward
sum is its value plus the larger of its children's, or plus nothing if both are negative.

**Hint 4.** One recursive function can do both jobs. It returns the best downward sum (one side
only, since the parent's path can't fork), and while it's at the node it updates a running
maximum with `val + max(left, 0) + max(right, 0)`. Start that maximum at the root's value, not 0,
for trees where every value is negative.
