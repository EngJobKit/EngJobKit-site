You are given an `m x n` grid of `0`s and `1`s, where `1` is land and `0` is water. An **island**
is a group of land cells joined edge to edge: up, down, left or right, but not diagonally.
Everything outside the grid is water.

The **area** of an island is the number of cells in it. Return the largest area of any island in
the grid, or `0` if there is no land.

**Example 1**

```
Input:  grid = [[1, 1, 0, 0, 0],
                [1, 0, 0, 1, 1],
                [0, 0, 1, 1, 0],
                [0, 1, 0, 1, 0]]
Output: 5
```

There are three islands, of 3, 5 and 1 cells. The one on the right winds through five cells.

```grid
1 1 0 0 0
1 0 0 1 1
0 0 1 1 0
0 1 0 1 0
highlight: 1,3 1,4 2,2 2,3 3,3
caption: the largest island: 5 cells
```

**Example 2**

```
Input:  grid = [[0, 0, 0],
                [0, 0, 0]]
Output: 0
```

No land, so no island.

**Example 3**

```
Input:  grid = [[1, 0, 1],
                [0, 1, 0],
                [1, 0, 1]]
Output: 1
```

The land cells touch only at their corners, so each one is an island of area 1.

**Constraints**

- `m == grid.length` and `n == grid[i].length`
- `1 <= m, n <= 50`
- Every `grid[i][j]` is `0` or `1`.
