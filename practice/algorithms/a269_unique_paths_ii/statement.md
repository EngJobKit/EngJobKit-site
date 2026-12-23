A robot stands in the top-left cell of a grid, `obstacleGrid`, and needs to reach the
bottom-right cell. It can only move one cell **right** or one cell **down** at a time. A cell
holding `1` is an obstacle the robot can't enter; a cell holding `0` is open.

Return the number of different paths from the top-left cell to the bottom-right cell. If either
of those cells is an obstacle, there are none.

**Example 1**

```
Input:  obstacleGrid = [[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]
Output: 4
```

Without the obstacle there would be 10 paths. The 6 that pass through it are gone.

```grid
0 0 0 0
0 0 1 0
0 0 0 0
highlight: 1,2
path: 0,0 1,0 1,1 2,1 2,2 2,3
caption: one of the 4 paths: down, right, down, right, right
```

**Example 2**

```
Input:  obstacleGrid = [[0, 1, 0], [0, 1, 0], [0, 0, 0]]
Output: 1
```

The obstacles fill the middle column above the bottom row, so the only path goes down the left
side and then along the bottom.

**Example 3**

```
Input:  obstacleGrid = [[0, 0], [0, 1]]
Output: 0
```

The bottom-right cell itself is an obstacle.

**Constraints**

- `1 <= m, n <= 100`, where `m = len(obstacleGrid)` and `n = len(obstacleGrid[0])`
- Every cell is `0` or `1`.
- The number of paths to any cell is at most `2 × 10^9`, so it fits in a 32-bit integer.
