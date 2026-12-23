**Hint 1.** The nodes below the target are easy: walk down `k` levels. The trouble is the nodes
reached by going up first, because a `TreeNode` has no link to its parent. What could you build
first so that stepping up is as easy as stepping down?

**Hint 2.** One traversal from the root can record every node's parent in a hash map. Then every
node has up to three neighbours, its left child, its right child and its parent, and the tree has
become an undirected graph.

**Hint 3.** "Every node exactly `k` steps away" in an unweighted graph is what breadth-first search
computes: start at the target and expand one ring at a time. After `k` rounds, the current ring is
the answer. Keep a set of visited nodes, or the search will step straight back the way it came.

**Hint 4.** Check `k = 0` (the answer is the target alone) and a `k` larger than any distance in
the tree (an empty list). Each node is recorded once and visited at most once, so the whole thing
is O(n).
