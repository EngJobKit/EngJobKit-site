**Hint 1.** Picture each valid gene as a node, joined to every gene one mutation away. You want the
fewest edges from `startGene` to `endGene`. Which search answers "fewest steps" when every step
costs the same?

**Hint 2.** [Breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) from
`startGene`, level by level: level k holds the genes k mutations away. The level on which
`endGene` first appears is the answer.

**Hint 3.** Comparing each gene with the whole bank to find its neighbors is O(N²). But a gene
has only 8 · 3 = 24 possible mutations. Generate them all and keep those found in a set of the
bank's genes: O(1) per check.

**Hint 4.** Remove a gene from the set as soon as you reach it: that marks it visited, so it is
never queued twice. Handle `startGene == endGene` (0) and `endGene` missing from the bank (-1)
before searching.
