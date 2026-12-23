## Understand the problem

A tree is a graph with two properties at once:

- **Connected**: every node can reach every other.
- **Acyclic**: no loops, so there is exactly one route between any two nodes.

Example 3 fails the first, and Example 2 fails both. Checking both directly takes two different
searches, but counting edges makes it simpler. Build any graph one edge at a time, starting from
`n` separate nodes, and watch the number of pieces:

- An edge that joins **two different pieces** merges them: one piece fewer.
- An edge **inside one piece** joins two nodes that were already connected, so it closes a loop
  and the number of pieces stays the same.

A tree ends as 1 piece with no loop-closing edges, so every edge merged two pieces, and going from
`n` pieces to 1 takes exactly **`n - 1` edges**. That gives a fast first test, and more:

- With fewer than `n - 1` edges the graph can't be connected; with more it must have a loop.
- With exactly `n - 1` edges, *no loop* implies *connected*: every edge merged two pieces, so the
  `n` pieces became 1. And *connected* implies *no loop*: reaching 1 piece needs all `n - 1`
  edges to merge, so none closed a loop.

So check the count, then check **just one** of the two properties. Example 2 shows why the count
alone isn't enough: four edges on five nodes, but one of them closes the loop 2-3-4, so the graph
ends in two pieces.

Edge cases: `n = 1` with no edges is a tree (one node, nothing to connect). `n = 2` with no edges is
not.

## Brute force

Check connectivity with one search from node 0, then check for loops by removing each edge in
turn: if its two ends are still connected without it, it was on a loop. That is one search per
edge, **O(E · (V + E))** for V nodes and E edges.

A tidier version adds the edges one at a time and, before adding each, searches from one end to see
whether the other end is already reachable. It is still a search per edge, and once the graph
built so far is one big piece, each search walks all of it: around 18 million steps for a star of
6,000 nodes.

## The key insight: remember the pieces, not the paths

Every one of those searches only answers "are `a` and `b` already in the same piece?", and pieces
only ever merge. [Union-find](#/algo/learn/data-structures/union-find) answers exactly that in
nearly O(1): each piece is a tree of parent links, the root at the top names the piece, `find(x)`
climbs to the root, and `union(a, b)` puts one root under the other.

On Example 2 (a node that is its own parent is a root, highlighted):

```array
label: parent
values: 0 1 2 3 4
highlight: 0..4
caption: 4 edges for 5 nodes: the count is right. Five pieces of one
---
label: parent
values: 0 0 2 3 4
highlight: 0 2 3 4
caption: edge 0-1: roots 0 and 1 differ. Put 1 under 0
---
label: parent
values: 0 0 2 2 4
highlight: 0 2 4
caption: edge 2-3: roots 2 and 3 differ. Put 3 under 2
---
label: parent
values: 0 0 2 2 2
highlight: 0 2
caption: edge 3-4: the root of 3 is 2, and 4 is its own root. Put 4 under 2
---
label: parent
values: 0 0 2 2 2
pointers: a=4 b=2
highlight: 2
caption: edge 4-2: both have root 2. Already connected: a loop, return False
```

The loop is found by the last edge, the moment it tries to join two nodes of the same piece:

```mermaid
flowchart LR
  n0((0)) --- n1((1))
  n2((2)) --- n3((3))
  n3 --- n4((4))
  n4 -. "same piece: a loop" .- n2
  class n2,n4 bad
```

## The solution

```solution
```

**Why it is correct.** If the count is wrong, it isn't a tree. If the count is right and some
union fails, that edge joined two nodes already connected, which is a loop. If the count is right
and every union succeeds, each of the `n - 1` edges merged two pieces, so the `n` single nodes
became one piece with no loop: a tree.

What to watch for:

- **The count check is not optional.** Without it, the union loop alone accepts any forest, such
  as Example 3, which has no loop but two pieces. Either check the count or also check that one
  piece is left.
- **Return as soon as a union fails.** There is nothing left to learn from the other edges.

## Another way: one search from node 0

With the count right, connectivity is enough, and one search checks it: start at node 0, follow
edges, and see whether all `n` nodes are reached.

```python
class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        neighbors = [[] for _ in range(n)]
        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)
        seen, stack = {0}, [0]
        while stack:
            for nxt in neighbors[stack.pop()]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        return len(seen) == n
```

It is O(V + E), the same as union-find in practice. The search never needs to detect a loop
itself, which sidesteps the classic undirected-graph trap: in a search that *does* look for
loops, the edge straight back to the node you came from is not a loop, so each step must
remember its parent (see
[cycles in undirected graphs](#/algo/learn/patterns/topological-sort-and-cycles)). Union-find has
the edge here over the search when the edges arrive one at a time, since it can answer after each
one without rebuilding anything.

## Complexity

- **Time: O(V + E · α(V))**, effectively O(V + E). Making the parent list is O(V); each edge costs
  two `find`s, each O(α(V))
  [amortized](#/algo/learn/complexity/amortized-analysis) with union by size and path halving. The
  count check returns at once for most bad inputs, so at most `n - 1` edges are processed.
- **Space: O(V)** for the parent and size lists.

## Pitfalls and variations

- **Checking only for loops.** A forest has no loops but isn't connected (Example 3).
- **Checking only the count.** Example 2 has the right count and is still not a tree.
- **Forgetting the lone node.** In "node 0 alone, a loop among the rest", node 0 has no edges at
  all. A search that starts from a node that has edges, or a dict built from the edges, never
  notices it. Use a list with one entry per node.
- **Treating the edge back to the parent as a loop** in a DFS that looks for loops: every
  undirected edge would look like one.
- **Union-find without either trick** can build a long chain of parent links (on a star, for
  example) and walk it on every `find`: O(V²). Union by size or path compression alone is enough
  to avoid it.
- **Which edge should go?** If the graph is a tree plus one extra edge, find the edge to remove:
  [Redundant Connection](#/algo/problem/a51_redundant_connection), the same union loop returning
  the failing edge.
- **How many pieces?** Counting the connected pieces of any graph is
  [Number of Connected Components in an Undirected Graph](#/algo/problem/a228_number_of_connected_components_in_an_undirected_graph):
  start at `n` and subtract 1 for each successful union.
- **Directed edges.** A rooted tree with arrows from parent to child also needs exactly one node
  with no incoming edge (the root) and every other node with exactly one incoming edge.
