A country has `n` cities, numbered `0` to `n - 1`, and some pairs of cities are joined by a direct
road. `isConnected` is an `n x n` matrix that records the roads: `isConnected[i][j]` is `1` when
cities `i` and `j` have a direct road and `0` when they don't. Roads work both ways, so the matrix
is symmetric, and every city counts as joined to itself (`isConnected[i][i]` is `1`).

A **province** is a group of cities that can all reach one another by road, directly or by
passing through other cities, with no road out to any city outside the group. Return the number
of provinces.

**Example 1**

```
Input:  isConnected = [[1, 0, 0, 1, 0],
                       [0, 1, 0, 1, 0],
                       [0, 0, 1, 0, 1],
                       [1, 1, 0, 1, 0],
                       [0, 0, 1, 0, 1]]
Output: 2
```

The roads are 0-3, 1-3 and 2-4. Cities 0 and 1 have no road between them, but both have one to
city 3, so 0, 1 and 3 form one province. Cities 2 and 4 form the other.

```grid
collabels: 0 1 2 3 4
rowlabels: 0 1 2 3 4
1 0 0 1 0
0 1 0 1 0
0 0 1 0 1
1 1 0 1 0
0 0 1 0 1
highlight: 0,3 1,3 2,4 3,0 3,1 4,2
dim: 0,0 1,1 2,2 3,3 4,4
caption: each road appears twice, once on each side of the diagonal
```

```mermaid
flowchart LR
  c0((0)):::accent --- c3((3)):::accent
  c1((1)):::accent --- c3
  c2((2)):::good --- c4((4)):::good
```

**Example 2**

```
Input:  isConnected = [[1, 0, 0],
                       [0, 1, 0],
                       [0, 0, 1]]
Output: 3
```

There are no roads at all, so each city is a province on its own.

**Example 3**

```
Input:  isConnected = [[1, 1, 0, 0],
                       [1, 1, 1, 0],
                       [0, 1, 1, 1],
                       [0, 0, 1, 1]]
Output: 1
```

The roads 0-1, 1-2 and 2-3 make a chain, so every city can reach every other: one province.

**Constraints**

- `1 <= n <= 200`, and `isConnected` is `n x n`.
- Every `isConnected[i][j]` is `0` or `1`.
- `isConnected[i][i] == 1` and `isConnected[i][j] == isConnected[j][i]`.
