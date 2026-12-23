**Hint 1.** Think of every word as a node, with an edge between two words that differ in exactly one
letter. The question becomes: what is the shortest path from `beginWord` to `endWord` in this
graph? Which search finds shortest paths when every edge has the same length?

**Hint 2.** [Breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths), level
by level: level 1 is `beginWord`, level 2 its neighbors, and so on. The level on which `endWord`
first appears is the answer. Return `0` at once if `endWord` isn't in the list.

**Hint 3.** Finding a word's neighbors by comparing it with every word in the list makes the search
O(N²). Generate them instead: a neighbor of `cold` matches one of the patterns `*old`, `c*ld`,
`co*d` or `col*`. How could you look up all the words that match a pattern in O(1)?

**Hint 4.** Before the search, put every word in a dict under each of its `L` patterns:
`"co*d" → ["cold", "cord"]`. During the search, a word's neighbors are the words in its `L`
buckets. Once a bucket has been expanded, everything in it has been seen, so delete it and never
scan it again.
