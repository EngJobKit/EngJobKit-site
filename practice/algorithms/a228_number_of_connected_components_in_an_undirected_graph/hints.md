**Hint 1.** Pick any node and search from it along the edges (DFS or BFS). Which nodes does the
search reach? What does that tell you about them?

**Hint 2.** One search finds exactly one whole component. To find them all, start a new search
from a node that no earlier search reached, and repeat until every node has been reached. The
answer is the number of searches you started.

**Hint 3.** Share a single `seen` list across all the searches, so that every node is explored
once in total. Searching again from every node, with a fresh `seen` each time, costs O(n) per
search and O(n²) in all.

**Hint 4.** Another way: [union-find](#/algo/learn/data-structures/union-find). Start with `n`
components, one per node. Each edge whose ends are in different groups merges two components into
one, so subtract 1; an edge inside a group changes nothing.
