## Understand the problem

Rooting the tree at `r` doesn't change its edges, only how we look at them, so the height for root
`r` is just the distance from `r` to the node farthest from it. We want the nodes whose farthest
node is as close as possible: the **centre** of the tree.

In Example 1, from each node:

| Root | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Farthest node | 4 | 4 | 0 or 4 | 0 | 0 | 0 or 4 |
| Height | 4 | 3 | **2** | 3 | 4 | 3 |

Only node 2 reaches height 2, so the answer is `[2]`.

Cases worth saying out loud:

- **One node** (`n = 1`, no edges): `[0]`, height 0.
- **Two nodes**: both are answers, height 1.
- **A chain** has one centre when it has an odd number of nodes and two when it has an even
  number (Example 2).
- **A star**: the hub alone.
- The answer never has more than two nodes; see below.

## Brute force

Run a [BFS](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) from every node to find its
height, then keep the nodes with the smallest one:

```python
def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
    neighbours = [[] for _ in range(n)]
    for a, b in edges:
        neighbours[a].append(b)
        neighbours[b].append(a)

    def height(root: int) -> int:
        """The number of BFS levels below root."""
        seen, level, depth = {root}, [root], -1
        while level:
            depth += 1
            next_level = []
            for x in level:
                for y in neighbours[x]:
                    if y not in seen:
                        seen.add(y)
                        next_level.append(y)
            level = next_level
        return depth

    heights = [height(v) for v in range(n)]
    best = min(heights)
    return [v for v in range(n) if heights[v] == best]
```

Each BFS is O(n) and there are `n` of them: **O(n²)**, 400 million steps for 20,000 nodes.

## The key insight: peel off the leaves, layer by layer

Two facts about trees do all the work.

**The farthest node from any node is a leaf.** If the farthest node `u` had another neighbour, one
not on the path back, that neighbour would be farther still.

**So removing every leaf at once lowers every remaining node's height by exactly one.** Everything
that was at the maximum distance was a leaf and is gone, and the node just before it on the path
is still there, one step closer. Heights all drop together, so the order between the remaining
nodes doesn't change, and a leaf is never strictly better than its neighbour. The best roots
survive every round.

That gives an algorithm that looks like [Kahn's algorithm](#/algo/learn/patterns/topological-sort-and-cycles):
keep each node's degree, take all the degree-1 nodes as the first layer, remove them, and any node
whose degree drops to 1 belongs to the next layer. Stop when at most two nodes are left.

Here is a tree of 10 nodes, coloured by the round in which each node is peeled:

```mermaid
flowchart LR
  n0((0)):::warn --- n1((1)):::purple
  n1 --- n2((2)):::good
  n2 --- n3((3)):::purple
  n3 --- n4((4)):::accent
  n4 --- n5((5)):::warn
  n1 --- n6((6)):::accent
  n6 --- n7((7)):::warn
  n3 --- n8((8)):::accent
  n8 --- n9((9)):::warn
```

Amber goes first, then blue, then purple, and green, node 2, is what's left. The degrees, round by
round (a blank cell is a node already removed):

```array
label: degree
values: 1 3 2 3 2 1 2 1 2 1
highlight: 0 5 7 9
caption: round 1: the leaves are 0, 5, 7 and 9. Ten nodes left
---
label: degree
values: _ 2 2 3 1 _ 1 _ 1 _
highlight: 4 6 8
caption: after removing them, 4, 6 and 8 drop to degree 1. Six nodes left
---
label: degree
values: _ 1 2 1 _ _ _ _ _ _
highlight: 1 3
caption: removing 4, 6 and 8 turns 1 and 3 into leaves. Three left: keep going
---
label: degree
values: _ _ 0 _ _ _ _ _ _ _
highlight: 2
caption: removing 1 and 3 leaves one node. The answer is [2]
```

The longest path in this tree is 7-6-1-2-3-4-5, six edges long, and node 2 is its middle. That is
the general picture: each round shortens the longest path by one edge at each end, so what
survives is the **middle of the longest path**, one node when its length is even, two adjacent
nodes when it is odd. That is why there are never more than two answers, and why the loop stops at
two.

## The solution

```solution
```

What to watch for:

- **Stop at two, not one.** With two nodes left, both are leaves of each other, and peeling them
  would leave nothing.
- **Peel whole layers.** Removing leaves one at a time from a queue and stopping when two nodes
  remain can stop in the middle of a layer. On the chain 0-1-2-3-4 the queue removes 0, 4 and 1
  and then stops with `{2, 3}`, but 3 has height 3 and 2 has height 2.
- **`n <= 2` comes first.** With one node there are no edges and no degree-1 nodes.
- A neighbour of a peeled leaf that was itself peeled earlier must be left alone; setting the
  peeled node's degree to 0 makes that check one comparison.

## Another way: the middle of the longest path

Find the longest path directly: a BFS from any node ends at one end of a longest path, `u`; a
second BFS from `u` ends at the other end, `v`. Record parents in the second BFS, walk from `v` back
to `u`, and return the middle one or two nodes of that path. It is also O(n), and a good second
answer to give, but the leaf peeling is shorter to write correctly and doesn't need the fact about
the first BFS proved on the spot.

## Complexity

- **Time: O(n).** Each node is peeled once, and when it is, its adjacency list is scanned once:
  O(n + edges) = O(n) in total.
- **Space: O(n)** for the adjacency lists, the degrees and the current layer.

## Pitfalls and variations

- **Leaves are never answers** once `n >= 3`, but the answer can still be a node of degree 2, as in
  a chain.
- **Tree height from a fixed root** is a plain DFS. The trick here is getting every root's height
  without n searches.
- **Every node's height, not just the best** (each node's *eccentricity*): two traversals with
  "rerooting", keeping each node's two deepest subtrees, give them all in O(n).
- **Minimise the total distance instead of the largest** (*Sum of Distances in Tree*): that point
  is the *centroid*, found with rerooting too. The centre and the centroid can be different nodes.
- **The length of the longest path** (*Diameter of a Tree*): twice the minimum height, minus one
  when there are two centres.
- **A general graph, not a tree**: the leaves no longer peel down to the centre. Finding the node
  with the smallest eccentricity needs a BFS from every node, or Floyd-Warshall for weighted edges.
