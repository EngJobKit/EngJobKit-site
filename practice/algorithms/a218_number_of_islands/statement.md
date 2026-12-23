You are given a map as an `m x n` grid of strings, where `"1"` is land and `"0"` is water.
Return the number of **islands**.

An island is a group of land cells joined edge to edge: a cell belongs to the same island as the
land directly above, below, left and right of it. Cells that touch only at a corner are not
joined. Everything outside the grid is water.

**Example 1**

```
Input:  grid = [["1", "1", "0", "0", "1"],
                ["1", "0", "0", "1", "1"],
                ["0", "0", "1", "0", "0"],
                ["1", "0", "0", "0", "1"]]
Output: 5
```

Three cells in the top-left corner form one island and three in the top-right another. The land
in the middle touches the top-right island only at a corner, so it is an island of its own, and
so are the two cells in the bottom corners.

```grid
1 1 0 0 1
1 0 0 1 1
0 0 1 0 0
1 0 0 0 1
highlight: 0,0 0,1 1,0 0,4 1,3 1,4 2,2 3,0 3,4
caption: 9 land cells in 5 islands
```

**Example 2**

```
Input:  grid = [["1", "1", "1"],
                ["1", "0", "1"],
                ["1", "1", "1"]]
Output: 1
```

The ring of land is one island. The water in the middle is a lake, which doesn't split it.

**Example 3**

```
Input:  grid = [["1", "0", "1"],
                ["0", "1", "0"],
                ["1", "0", "1"]]
Output: 5
```

No two land cells share an edge, so each one is an island.

**Constraints**

- `m == grid.length` and `n == grid[i].length`
- `1 <= m, n <= 100`
- Every `grid[i][j]` is `"0"` or `"1"`.
