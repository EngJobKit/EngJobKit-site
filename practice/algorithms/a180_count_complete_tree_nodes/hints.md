**Hint 1.** Suppose the tree were perfect: every level full. If you knew it had h levels, how many
nodes would it have? How fast can you find h?

**Hint 2.** In a complete tree the leftmost path down from the root is the longest one and the
rightmost path the shortest. Walk both. When are they the same length, and what does that tell
you about the tree?

**Hint 3.** When the two paths differ, the tree is not perfect, but look at the root's two
subtrees: both are complete, and at least one of them is perfect. Count each subtree with the same
method and add 1 for the root. The perfect one answers straight away, so only one branch goes
deep.

**Hint 4.** A perfect tree with h levels has `2^h - 1` nodes (`(1 << h) - 1`). Each step walks two
paths of O(log n) nodes, and there are O(log n) steps down the deep branch: O(log² n) in all. Test
an empty tree, a single node and a last level with just one node.
