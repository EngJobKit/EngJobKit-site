A graph has `n` nodes, labeled `0` to `n - 1`, and a list of undirected `edges`: `edges[i] = [a, b]`
joins nodes `a` and `b`.

A **connected component** is a group of nodes that can all reach each other along edges, and can't
reach any node outside the group. Return the number of connected components. A node with no edges
is a component on its own.

**Example 1**

```
Input:  n = 6, edges = [[0, 2], [2, 4], [1, 5]]
Output: 3
```

The components are `{0, 2, 4}`, `{1, 5}` and `{3}`. Node 3 has no edges, so it is a component by
itself.

```mermaid
flowchart LR
  n0((0)):::accent --- n2((2)):::accent
  n2 --- n4((4)):::accent
  n1((1)):::good --- n5((5)):::good
  n3((3)):::warn
```

**Example 2**

```
Input:  n = 4, edges = [[0, 1], [1, 2], [2, 3], [3, 0]]
Output: 1
```

The four edges form a loop through every node, so there is one component. The loop's extra edge
doesn't create another one.

**Example 3**

```
Input:  n = 3, edges = []
Output: 3
```

No edges at all: every node is its own component.

**Constraints**

- `1 <= n <= 10^4`
- `0 <= len(edges) <= 10^4`
- `edges[i] = [a, b]` with `0 <= a, b < n` and `a != b`
- No two edges join the same pair of nodes.
