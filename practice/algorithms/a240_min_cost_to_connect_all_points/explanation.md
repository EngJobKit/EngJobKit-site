## Understand the problem

Every point can be cabled to every other, so the input is a **complete graph**: `n` nodes and an
edge between every pair, `n(n - 1) / 2` edges in all, weighted by Manhattan distance. We want the
cheapest set of edges that leaves every point connected.

That set never contains a cycle: remove any edge of a cycle and the points stay connected, for
less. A connected set of edges with no cycle is a tree, so the answer is the weight of a
**minimum spanning tree** (MST), which has exactly `n - 1` edges.

In Example 1 (A, B, C, D in order), the six possible cables cost:

| | B | C | D |
|---|---|---|---|
| **A** | 4 | 4 | 10 |
| **B** | | 6 | 6 |
| **C** | | | 6 |

A-B and A-C are the two cheapest and form no cycle, so both go in. Every remaining edge to D costs
at least 6, so the MST costs 4 + 4 + 6 = 14. Which 6 is used doesn't matter: only the total is
asked for.

Cases worth noting:

- **One point**: 0.
- **Ties** are common (points on a lattice, Example 1), and harmless.
- **Coordinates up to a million**: a single cable can cost 4,000,000. The total still fits a
  32-bit integer, because a spanning tree of points in a square can't be much longer than a few
  dozen times its side, but a sum of all the pairwise distances wouldn't.

## Brute force

Trying every spanning tree is hopeless: a complete graph on `n` nodes has `n^(n-2)` of them. The
honest first algorithm is Prim's rule applied literally: grow a tree from point 0, and at each step
scan every (inside, outside) pair for the cheapest link:

```python
def minCostConnectPoints(self, points: list[list[int]]) -> int:
    def dist(p, q):
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    tree, outside, total = [points[0]], points[1:], 0
    while outside:
        cost, q = min((dist(p, q), i) for p in tree for i, q in enumerate(outside))
        total += cost
        tree.append(outside.pop(q))
    return total
```

Step `k` looks at `k · (n - k)` pairs, about `n³ / 6` in all: **O(n³)**, over 160 million
distance computations for 1,000 points. It recomputes the same distances at every step.

## The key insight: remember each point's cheapest link

Two facts make the greedy choice safe and cheap.

**The cut property.** Split the points into the tree so far and the rest. The cheapest edge
crossing between the two sides belongs to some minimum spanning tree (if an MST didn't use it,
swapping it in for the MST's own crossing edge would cost no more). So Prim's step, "add the
cheapest link out of the tree", never needs undoing. That is a [greedy](#/algo/learn/patterns/greedy)
algorithm with an exchange argument behind it.

**Only one new point changes anything.** After a point joins the tree, an outside point's cheapest
link into the tree is either what it was, or its link to the newcomer. So keep an array
`cost[v]` = the cheapest link from `v` into the tree, and after adding point `u`, lower each
`cost[v]` to `dist(u, v)` where that is smaller. Each step is then two passes over the outside
points: one to find the smallest `cost`, one to update.

Example 1, with `cost` for A, B, C, D (a blank cell is a point already in the tree):

```array
label: cost
values: 0 inf inf inf
highlight: 0
caption: start the tree at A, for free
---
label: cost
values: _ 4 4 10
highlight: 1
caption: A joined: B and C can link for 4, D for 10. Take B (cost 4)
---
label: cost
values: _ _ 4 6
highlight: 2
caption: B joined: D's link drops to 6, C stays 4. Take C (total 8)
---
label: cost
values: _ _ _ 6
highlight: 3
caption: C joined: D's best is still 6. Take D (total 14)
```

## The solution

```solution
```

The code starts the tree at point 0 and keeps the outside points in a list beside their costs.
Taking point `i` out moves the last point into its slot, so the list shrinks in O(1) and both
passes only look at points still outside.

What to watch for:

- **Add the point with the smallest `cost`, not the one nearest the last point added.** The
  cheapest link can attach to any point already in the tree; `cost` remembers that.
- **No visited check when updating** is needed here, because points in the tree are no longer in
  the list. With a `visited` array instead, skip visited points in both passes.
- **No graph is ever built.** Distances are computed on the fly, each pair at most once in each
  direction.

## Complexity

- **Time: O(n²).** There are `n - 1` steps, and each makes two passes over at most `n` points.
- **Space: O(n)** for the outside list and the costs.

For a complete graph this is optimal, since every one of the `n²/2` distances may matter. It is
also why no heap is used:

| Approach | Time | 1,000 points |
|---|---|---|
| Prim's, array of costs (this solution) | O(n²) | about 1 million distance updates |
| Prim's with a heap of links | O(n² log n) | up to 500,000 heap entries |
| Kruskal's: sort every edge, union-find | O(n² log n) | 500,000 edges to build and sort |
| Literal Prim's, rescanning all pairs | O(n³) | 160 million distances |

The heap version of Prim's, O(E log V), is the right choice for a **sparse** graph, where E is
close to V. When every pair is an edge, E is V², and the simple array wins. Kruskal's is a fine
answer too, and the tests allow it, but say why the array version of Prim's is better for dense
graphs.

## Another way: Kruskal's algorithm

Build every edge, sort by cost, and add each edge whose ends are not yet connected, checked with
[union-find](#/algo/learn/data-structures/union-find), until `n - 1` edges are in:

```python
def minCostConnectPoints(self, points: list[list[int]]) -> int:
    n = len(points)
    edges = sorted(
        (abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]), i, j)
        for i in range(n)
        for j in range(i + 1, n)
    )
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total, joined = 0, 0
    for cost, i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            total += cost
            joined += 1
            if joined == n - 1:
                break
    return total
```

It is the better choice when the edges are given as a list and the graph is sparse, or when they
arrive already sorted.

## Pitfalls and variations

- **Joining each point to its nearest neighbour** can leave separate groups (two far clusters each
  link internally) and misses the bridge between them.
- **Shortest paths are a different problem.** Dijkstra minimizes the distance from one source;
  the MST minimizes the total length of all cables. Their trees can differ.
- **Euclidean distance instead**: the same algorithms, with a float total.
- **Some cables already laid** (cost 0): put those points in the tree first, or union them before
  Kruskal's starts.
- **Faster for huge point sets**: for Manhattan distance, only about 4 nearest neighbours per
  point, one in each 45-degree sector, can be in the MST, which brings it to O(n log n). Knowing
  this exists is plenty in an interview.
- **The redundant edge in a tree plus one** is union-find's other classic use:
  [Redundant Connection](#/algo/problem/a51_redundant_connection).
