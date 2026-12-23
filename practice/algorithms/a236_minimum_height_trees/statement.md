You are given a tree with `n` nodes, labelled `0` to `n - 1`, as a list of `n - 1` undirected
edges: `edges[i] = [a, b]` joins nodes `a` and `b`. Any node can be picked as the root. The
**height** of the tree with root `r` is the number of edges on the longest path from `r` down to a
leaf, which is the distance from `r` to the node farthest from it.

Return every node that, picked as the root, gives the smallest possible height. The order of the
list doesn't matter.

**Example 1**

```
Input:  n = 6, edges = [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5]]
Output: [2]
```

With node 2 as the root, no node is more than 2 edges away. Rooted at 1 or 3, the far end of the
chain is 3 edges away, and every other root is worse still.

```mermaid
flowchart LR
  n0((0)) --- n1((1))
  n1 --- n2((2)):::good
  n2 --- n3((3))
  n3 --- n4((4))
  n2 --- n5((5))
```

**Example 2**

```
Input:  n = 4, edges = [[0, 1], [1, 2], [2, 3]]
Output: [1, 2]
```

A chain of four nodes: rooted at 1 or at 2, the height is 2. Rooted at either end, it is 3.

**Example 3**

```
Input:  n = 1, edges = []
Output: [0]
```

A single node is a tree of height 0.

**Constraints**

- `1 <= n <= 2 * 10^4`
- `len(edges) == n - 1`
- `edges[i] = [a, b]` with `0 <= a, b < n` and `a != b`.
- The edges form a tree: every node is connected, and there are no cycles.
