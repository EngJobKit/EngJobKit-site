An image is stored as an `n x n` matrix of integers, one per pixel. Rotate it a quarter turn
(90 degrees) **clockwise**, in place: rearrange the values inside `matrix` itself rather than
building a second matrix. The method returns nothing; the tests read `matrix` after the call.

After the turn, the top row becomes the right column, the right column becomes the bottom row,
and so on round the square.

The tests can only check the result, but the interviewer expects O(1) extra space: no copy of
the matrix, not even a temporary one.

**Example 1**

```
Input:  matrix = [[1, 2],
                  [3, 4]]
Output: [[3, 1],
         [4, 2]]
```

The top row `1, 2` becomes the right column, read top to bottom.

**Example 2**

```
Input:  matrix = [[7, 0, 3],
                  [5, 9, 2],
                  [8, 6, 4]]
Output: [[8, 5, 7],
         [6, 9, 0],
         [4, 2, 3]]
```

The left column, read bottom to top (`8, 5, 7`), becomes the top row. The centre stays put.

```grid
7 0 3
5 9 2
8 6 4
highlight: 0,0 0,1 0,2
caption: before: the top row
---
8 5 7
6 9 0
4 2 3
highlight: 0,2 1,2 2,2
caption: after: the same values down the right column
```

**Example 3**

```
Input:  matrix = [[10, -1, 4, 6],
                  [3, 8, -5, 0],
                  [2, 2, 7, 1],
                  [-9, 5, 3, 11]]
Output: [[-9, 2, 3, 10],
         [5, 2, 8, -1],
         [3, 7, -5, 4],
         [11, 1, 0, 6]]
```

The four corners trade places in a cycle: `10` moves to the top-right, `6` to the bottom-right,
`11` to the bottom-left and `-9` to the top-left.

**Constraints**

- `n == len(matrix) == len(matrix[i])`
- `1 <= n <= 20`
- `-1000 <= matrix[i][j] <= 1000`
