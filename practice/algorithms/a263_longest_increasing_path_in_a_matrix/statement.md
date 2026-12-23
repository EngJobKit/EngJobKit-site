Given a matrix of integers with `m` rows and `n` columns, return the length of the longest
strictly increasing path in it.

A path starts at any cell and moves one step at a time to a neighbouring cell: up, down, left or
right. It can't move diagonally or leave the matrix. Each step must go to a strictly larger
value. The length of a path is the number of cells on it.

**Example 1**

```
Input:  matrix = [[5, 4, 1], [6, 2, 3], [7, 8, 0]]
Output: 6
```

The longest path is 1, 4, 5, 6, 7, 8.

```grid
5 4 1
6 2 3
7 8 0
path: 0,2 0,1 0,0 1,0 2,0 2,1
caption: 1 → 4 → 5 → 6 → 7 → 8: left, left, down, down, right
```

**Example 2**

```
Input:  matrix = [[1, 2], [4, 3]]
Output: 4
```

1, 2, 3, 4: right, down, then left. A path can turn in any direction.

**Example 3**

```
Input:  matrix = [[4, 4], [4, 4]]
Output: 1
```

Equal values don't count as increasing, so every path is a single cell.

**Constraints**

- `1 <= m, n <= 200`
- `0 <= matrix[i][j] <= 2^31 - 1`
