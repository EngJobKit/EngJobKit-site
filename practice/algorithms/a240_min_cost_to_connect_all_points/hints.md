**Hint 1.** Every pair of points could be joined, so this is a complete graph with `n(n - 1) / 2`
weighted edges. The cheapest set of edges that connects all the nodes never has a cycle (drop any
edge of a cycle and everything stays connected, for less). It is a *minimum spanning tree*.

**Hint 2.** Kruskal's algorithm: sort all the edges by cost and keep each one that joins two
groups not yet connected, using [union-find](#/algo/learn/data-structures/union-find). It works,
but here there are about 500,000 edges to build and sort.

**Hint 3.** Prim's algorithm grows one tree instead: start from any point, and repeatedly add the
point outside the tree that is cheapest to link to it. Keep, for every outside point, the cost of
its cheapest link into the tree so far.

**Hint 4.** With that array, each step is a scan for the smallest cost, then one pass to lower the
costs using the newly added point: O(n) per step and O(n²) in all. In a complete graph that beats
any heap, which would hold up to n² entries.
