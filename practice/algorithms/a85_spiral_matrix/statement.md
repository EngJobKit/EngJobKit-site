Given an `m x n` matrix of integers, return all of its elements in **spiral order**: start at the
top-left corner and walk clockwise around the outside (along the top row to the right, down the
right column, back along the bottom row, up the left column), then keep spiralling inwards, ring
by ring, until every element has been visited exactly once.

**Example 1**

```
Input:  matrix = [[5, 1, 9, 11],
                  [2, 4, 8, 10],
                  [13, 3, 6, 7]]
Output: [5, 1, 9, 11, 10, 7, 6, 3, 13, 2, 4, 8]
```

The outer ring gives `5, 1, 9, 11`, then `10, 7` down the right, `6, 3, 13` back along the
bottom and `2` up the left. What is left inside is the single row `4, 8`.

```grid
5 1 9 11
2 4 8 10
13 3 6 7
path: 0,0 0,1 0,2 0,3 1,3 2,3 2,2 2,1 2,0 1,0 1,1 1,2
caption: the spiral through a 3 x 4 matrix
```

**Example 2**

```
Input:  matrix = [[2, 7],
                  [9, 4],
                  [1, 8],
                  [6, 3]]
Output: [2, 7, 4, 8, 3, 6, 1, 9]
```

A tall, narrow matrix is one ring: across the top, down the right column, back along the bottom
and up the left column.

**Example 3**

```
Input:  matrix = [[3],
                  [-5],
                  [8]]
Output: [3, -5, 8]
```

With a single column the spiral is just a walk down it.

**Constraints**

- `m == len(matrix)`, `n == len(matrix[i])`
- `1 <= m, n <= 50`
- `-100 <= matrix[i][j] <= 100`
