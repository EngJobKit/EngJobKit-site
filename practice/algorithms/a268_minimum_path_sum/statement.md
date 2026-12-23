You are given a grid of non-negative numbers, `grid`, with `m` rows and `n` columns. Walk from the
top-left cell to the bottom-right cell, moving only **right** or **down** one cell at a time. The
cost of a walk is the sum of every cell it visits, the first and the last included. Return the
smallest possible cost.

**Example 1**

```
Input:  grid = [[2, 1, 7, 3], [4, 8, 9, 1], [3, 1, 2, 2]]
Output: 14
```

Go down the first column and then along the bottom row: 2 + 4 + 3 + 1 + 2 + 2 = 14. Starting with
the cheap step right onto the 1 looks good, but every walk from there has to cross the 7 or the 8.

```grid
2 1 7 3
4 8 9 1
3 1 2 2
path: 0,0 1,0 2,0 2,1 2,2 2,3
caption: the cheapest walk: 2 + 4 + 3 + 1 + 2 + 2 = 14
```

**Example 2**

```
Input:  grid = [[4, 0, 7]]
Output: 11
```

With one row there is only one walk, straight to the right.

**Example 3**

```
Input:  grid = [[5, 9], [0, 3]]
Output: 8
```

Down onto the 0, then right: 5 + 0 + 3.

**Constraints**

- `1 <= m, n <= 200`, where `m = len(grid)` and `n = len(grid[0])`
- `0 <= grid[i][j] <= 200`
