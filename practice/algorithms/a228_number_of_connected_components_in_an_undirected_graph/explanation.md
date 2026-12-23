## Understand the problem

The edges split the nodes into groups: inside a group every node can reach every other, and no
edge leaves the group. We want the number of groups.

A search from any node, depth-first or breadth-first, reaches exactly the nodes of that node's
component: everything connected to it, and nothing else (see
[graph traversal](#/algo/learn/patterns/graph-traversal)). So components and searches line up one
to one.

Things to notice before coding:

- **Nodes with no edges count.** In Example 1, node 3 appears in no edge, yet it is a component.
  If the graph is built as a dict from the edges, node 3 is never in it. Build one list per node.
- **Loops don't matter.** Example 2's fourth edge joins two nodes that were already connected; the
  answer is still 1. Only "who can reach whom" counts.
- **With no edges**, the answer is `n` (Example 3).

## Brute force

Search from every node, each time with a fresh `seen` set, and collect each search's set of nodes
(as a `frozenset`) in a set of components. The answer is the number of different sets.

It is correct, but every node of a component repeats the same search: a component of size `k`
costs about `k` searches of `k` nodes each. For one component of 4,000 nodes that is 16 million
steps, where the input has only 9,000 nodes and edges.

## The key insight: one shared `seen`, one search per component

If node `x` was reached by an earlier search, its component has already been found: searching from
`x` again would only rediscover it. So keep **one** `seen` list for the whole run, go through the
nodes in order, and start a search only from a node that is not yet seen. Each search marks one
whole component, and the answer is the number of searches started.

On Example 1, writing the number of the search that reached each node:

```array
label: component
values: 1 _ 1 _ 1 _
pointers: start=0
highlight: 0 2 4
caption: node 0 is unseen: search 1 reaches 0, 2 and 4
---
label: component
values: 1 2 1 _ 1 2
pointers: start=1
highlight: 1 5
caption: node 1 is unseen: search 2 reaches 1 and 5
---
label: component
values: 1 2 1 3 1 2
pointers: start=3
highlight: 3
caption: node 2 is seen, node 3 is not: search 3 finds 3 alone
---
label: component
values: 1 2 1 3 1 2
pointers: start=5
caption: nodes 4 and 5 are seen: no more searches. The answer is 3
```

Every node is pushed onto a stack once, when it is first seen, and every edge is looked at twice
(once from each end), so all the searches together cost O(V + E).

## The solution

```solution
```

**Why it is correct.** Each search starts at a node no earlier search reached, so it is in a
component not counted yet, and the search marks all of that component. Every node is eventually
either a starting node or marked by a search, so every component is counted, and none is counted
twice because its nodes are all marked by its first search.

What to watch for:

- **Mark a node when you push it**, not when you pop it. Marking on pop lets a node be pushed once
  per neighbor that sees it first; the count stays right, but the stack can grow to O(E).
- **An explicit stack instead of recursion.** A recursive DFS goes as deep as the longest path it
  follows, up to `n` calls. Python's default limit is about 1,000, and Java and C++ also have
  limited stacks. The loop avoids the problem entirely. A queue (BFS) works just as well here.

## Another way: union-find

[Union-find](#/algo/learn/data-structures/union-find) works straight from the edge list, without
building the graph. Start with `n` components, one per node. Each edge whose ends have different
roots merges two components: subtract 1. An edge whose ends already share a root (like Example 2's
fourth edge) changes nothing.

```python
class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving
                x = parent[x]
            return x

        components = n
        for a, b in edges:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb  # merge the two components
                components -= 1
        return components
```

This uses path halving only; adding union by size (as in
[Graph Valid Tree](#/algo/problem/a227_graph_valid_tree)) guarantees the bound below. Union-find
shines when the edges arrive one at a time and the count is needed after each: the search has to
start over, while union-find just processes the new edge.

## Complexity

- **Time: O(V + E).** Building the lists reads each edge once. Across all the searches, each node
  is pushed and popped once and each edge is examined twice. Union-find is O(V + E · α(V)), the
  same in practice.
- **Space: O(V + E)** for the adjacency lists, plus O(V) for `seen` and the stack. Union-find
  needs only the O(V) parent list.

## Pitfalls and variations

- **Missing the lone nodes**: counting components among the nodes that appear in edges gives 2 for
  Example 1 instead of 3. Looping over `range(n)` covers them.
- **Adding an edge in one direction only.** The graph is undirected, so `b` must be in `a`'s list
  and `a` in `b`'s. With one direction, a search from `4` in Example 1 can't get back to `0`.
- **Counting edges or loops instead of searches.** `n - len(edges)` is right only when there are no
  loops (a forest); Example 2 has 4 edges on 4 nodes and still 1 component.
- **The size of each component, or the largest one.** Count the nodes each search marks, or keep a
  size per root in union-find.
- **Is the whole graph a tree?** One component and no loops:
  [Graph Valid Tree](#/algo/problem/a227_graph_valid_tree).
- **Components defined by shared values** rather than explicit edges, such as accounts that share
  an email address: [Accounts Merge](#/algo/problem/a52_accounts_merge).
- **The graph given as an adjacency matrix**, `isConnected[i][j] == 1`: the same search, reading
  row `i` for node `i`'s neighbors, O(n²) because the matrix has n² entries.
- **Removing edges over time.** Union-find can't split a group. If all the removals are known in
  advance, process them backwards as additions.
