## Understand the problem

A tree with `n` nodes always has `n - 1` edges: start with one node, and each edge brings in one
more. Here there are `n` edges on `n` connected nodes, one more than a tree needs, so the graph
has **exactly one loop**.

- Remove an edge **on the loop**, and its two ends are still joined the other way round. The graph
  stays connected and the loop is gone: a tree.
- Remove an edge **off the loop**, and the graph falls into two pieces, because that edge was the
  only way across.

So the edges we may remove are exactly the loop's, and the answer is the loop's edge that comes
**last in the list**. In Example 1 the loop is 1, 3, 4:

```array
label: edges
values: 3-1 2-5 1-4 5-1 4-3 2-6
highlight: 0 2 4
caption: the loop's edges are 0, 2 and 4: the last of them is the answer
```

Cases worth saying out loud:

- **The last edge isn't always the answer.** In Examples 1 and 3 it is off the loop.
- **Every edge may be on the loop** (Example 2); then the answer is the last edge.
- **Return the edge as it is written**: `[4, 3]`, not `[3, 4]`.

## Brute force: unplug and check

Try removing each edge, the last one first, and search the rest from any node. The first removal
that leaves every node reachable is the answer:

```python
for i in range(len(edges) - 1, -1, -1):
    if is_connected(edges[:i] + edges[i + 1 :]):
        return edges[i]
```

Each check is a [DFS](#/algo/learn/patterns/graph-traversal) over the whole graph, O(n), and there
may be n of them: **O(n²)**. When the loop's edges are at the front of a list of 10,000, that is
about 10^8 steps.

## Turn it round: plug the cables in one at a time

Instead of removing edges from the finished graph, build it up in order. For each new edge
`[a, b]`, ask: **are `a` and `b` already connected?**

- **No**: the edge joins two separate groups. No loop yet, so keep it.
- **Yes**: there is already a path from `a` to `b`, and this edge completes a loop.

In Example 1, the edge `[5, 1]` joins two groups:

```mermaid
flowchart LR
  a3((3)) --- a1((1)):::accent
  a1 --- a4((4))
  a1 -. new .- a5((5)):::accent
  a5 --- a2((2))
```

But when `[4, 3]` arrives, 4 and 3 are already connected through 1, so it closes the loop:

```mermaid
flowchart LR
  b3((3)):::bad --- b1((1))
  b1 --- b4((4)):::bad
  b3 -. new .- b4
  b1 --- b5((5))
  b5 --- b2((2))
```

The graph has only one loop, and the loop is complete exactly when its last edge goes in. So the
**first edge whose ends are already connected is the loop's last edge**: the answer. There is no
need to look at the rest of the list, or to compare candidates.

Checking "already connected?" with a search from `a` works, but each search can walk everything
built so far: O(n) per edge, **O(n²)** again. The searches keep rediscovering the same groups, and
groups only ever merge.

## The key insight: remember the groups, not the paths

We never need the path between `a` and `b`, only whether one exists.
[Union-find](#/algo/learn/data-structures/union-find) stores just that. Each group is a tree of
parent links, and the root at the top names the group:

- `find(x)` climbs from `x` to its root. Same root means same group.
- `union(a, b)` puts one root under the other, merging the two groups.

Example 1 in the parent list. A node that is its own parent is a root (highlighted):

```array
label: parent
values: _ 1 2 3 4 5 6
highlight: 1..6
caption: start: six groups of one. Index 0 is unused
---
label: parent
values: _ 3 2 3 4 5 6
highlight: 2..6
caption: edge 3-1: roots 3 and 1 differ. Put 1 under 3
---
label: parent
values: _ 3 2 3 4 2 6
highlight: 2 3 4 6
caption: edge 2-5: put 5 under 2
---
label: parent
values: _ 3 2 3 3 2 6
highlight: 2 3 6
caption: edge 1-4: the root of 1 is 3. Put 4 under 3
---
label: parent
values: _ 3 3 3 3 2 6
highlight: 3 6
caption: edge 5-1: roots 2 and 3. The smaller group goes under 3
---
label: parent
values: _ 3 3 3 3 2 6
pointers: b=3 a=4
highlight: 3
caption: edge 4-3: the root of both is 3. Already connected: return [4, 3]
```

Note that the last union linked the **roots**, 2 and 3, though the edge was between 5 and 1. The
tree of parent links isn't the network. It only records who is with whom.

## The solution

```solution
```

**Why it's correct.** After each successful `union`, two nodes have the same root exactly when the
edges so far connect them. An edge whose ends have different roots can't close a loop, since that
needs a path between them already. The first edge whose ends share a root does close one, and it is
the graph's only loop, so all of its other edges came earlier in the list.

`union` returning `False` for "already together" is what makes the main loop so short. The same
`UnionFind` class, copied unchanged, answers most connectivity questions.

## Complexity

- **Time: O(n · α(n))**, which is O(n) in practice. Each edge costs two `find`s. With union by size
  and path compression together, a `find` costs O(α(n))
  [amortized](#/algo/learn/complexity/amortized-analysis), where α (the inverse Ackermann function)
  is at most 4 for any input you'll meet.
- **Space: O(n)** for the two lists.

The two tricks matter. Take the edges 1-2, 1-3, 1-4 and 1-5, always link `parent[ra] = rb`, and use
neither trick. Each union puts the whole tree under one new node, so the parent links form a chain,
and every `find(1)` walks all of it: O(n²) in total.

```mermaid
flowchart LR
  p1((1)) --> p2((2)) --> p3((3)) --> p4((4)) --> p5((5)):::bad
```

With union by size, each new node goes under the big group's root, and every path has length 1:

```mermaid
flowchart BT
  s2((2)) --> s1((1)):::good
  s3((3)) --> s1
  s4((4)) --> s1
  s5((5)) --> s1
```

Either trick alone brings a `find` down to O(log n) (amortized, for path compression), so if you're
short of time, write one of them and mention the other.

## Another way: peel off the leaves

Without union-find, look for the loop directly. A node with one neighbour can't be on the loop, so
remove it. That may leave its neighbour with only one, so remove that too, and so on. The nodes
that survive are the loop:

```python
from collections import defaultdict


def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
    neighbours = defaultdict(set)
    for a, b in edges:
        neighbours[a].add(b)
        neighbours[b].add(a)
    leaves = [x for x in neighbours if len(neighbours[x]) == 1]
    while leaves:
        leaf = leaves.pop()
        (only,) = neighbours.pop(leaf)
        neighbours[only].remove(leaf)
        if len(neighbours[only]) == 1:
            leaves.append(only)
    # Only the loop is left: the answer is the last edge with both ends on it.
    for a, b in reversed(edges):
        if a in neighbours and b in neighbours:
            return [a, b]
```

It's O(n) time and space, and the same idea as
[Kahn's algorithm](#/algo/learn/patterns/topological-sort-and-cycles). But it needs the whole graph
before it can start, while union-find spots the loop as the edges arrive.

## Pitfalls and variations

- **Comparing parents instead of roots.** `parent[a] == parent[b]` misses connected nodes that sit
  at different depths. Always compare `find(a)` with `find(b)`.
- **Linking the nodes instead of the roots.** `parent[a] = b` tears `a` out of its old group, and
  the rest of that group is forgotten. Link `parent[ra] = rb`.
- **Off by one.** The nodes are numbered from 1, so the lists need `n + 1` entries.
- **A `seen` set of nodes isn't enough.** Two nodes that have both appeared before may still be in
  different groups, like 5 and 1 in Example 1.
- **Is this graph a valid tree?** The same loop: it is when there are exactly `n - 1` edges and no
  `union` fails.
- **How many separate networks are there?** Start a counter at `n` and subtract 1 for each
  successful `union`.
- **What if the cables have costs?** To keep the cheapest tree, sort the edges by cost and keep
  each one whose `union` succeeds. That is Kruskal's minimum spanning tree.
- **What if the edges are one-way?** Then "connected" isn't enough. In a rooted tree every node but
  the root has exactly one parent, so also look for a node with two parents: one of its two
  incoming edges must go.

[Accounts Merge](#/algo/problem/a52_accounts_merge) uses the same class on groups that are linked
through shared values. For loops in a **directed** graph, see
[Course Schedule](#/algo/problem/a12_course_schedule).
