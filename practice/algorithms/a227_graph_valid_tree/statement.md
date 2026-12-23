A graph has `n` nodes, labeled `0` to `n - 1`, and a list of undirected `edges`: `edges[i] = [a, b]`
joins nodes `a` and `b`, and can be crossed either way.

Return `True` if these edges make the graph a **tree**: every node can reach every other node, and
there are no loops (no way to leave a node and come back to it without reusing an edge). Return
`False` otherwise.

**Example 1**

```
Input:  n = 6, edges = [[0, 3], [3, 1], [3, 4], [4, 2], [4, 5]]
Output: True
```

Every node is connected, and there is exactly one route between any two nodes.

```mermaid
flowchart LR
  n0((0)) --- n3((3))
  n3 --- n1((1))
  n3 --- n4((4))
  n4 --- n2((2))
  n4 --- n5((5))
```

**Example 2**

```
Input:  n = 5, edges = [[0, 1], [2, 3], [3, 4], [4, 2]]
Output: False
```

Nodes 2, 3 and 4 form a loop, and nodes 0 and 1 can't reach them. Four edges on five nodes is the
right number for a tree, but these four are in the wrong places.

```mermaid
flowchart LR
  n0((0)) --- n1((1))
  n2((2)):::bad --- n3((3)):::bad
  n3 --- n4((4)):::bad
  n4 --- n2
```

**Example 3**

```
Input:  n = 4, edges = [[0, 1], [2, 3]]
Output: False
```

There are no loops, but the graph is in two pieces: 0 can't reach 2.

**Constraints**

- `1 <= n <= 10^4`
- `0 <= len(edges) <= 10^4`
- `edges[i] = [a, b]` with `0 <= a, b < n` and `a != b`
- No two edges join the same pair of nodes.
