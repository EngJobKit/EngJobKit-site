You are given an `m x n` matrix of integers. Wherever the matrix holds a `0`, set that zero's
entire row and entire column to `0`. Only the zeros that are in the matrix at the start count:
a cell that becomes `0` along the way doesn't clear its own row and column.

Change `matrix` in place. The method returns nothing; the tests read `matrix` after the call.

The tests can only check the result, but the interviewer will push for less memory: a copy of the
matrix uses O(m · n) extra space, remembering the rows and columns uses O(m + n), and the best
answer uses O(1).

**Example 1**

```
Input:  matrix = [[3, 8, 1, 6],
                  [4, 0, 2, 7],
                  [9, 5, 7, 3]]
Output: [[3, 0, 1, 6],
         [0, 0, 0, 0],
         [9, 0, 7, 3]]
```

The only zero is in row 1 and column 1, so those are cleared and everything else stays.

```grid
3 8 1 6
4 0 2 7
9 5 7 3
highlight: 1,1
caption: before
---
3 0 1 6
0 0 0 0
9 0 7 3
highlight: 0,1 1,0 1,1 1,2 1,3 2,1
caption: after: row 1 and column 1 are cleared
```

**Example 2**

```
Input:  matrix = [[5, 2, 8, 1],
                  [9, 0, 3, 4],
                  [6, 7, 1, 0]]
Output: [[5, 0, 8, 0],
         [0, 0, 0, 0],
         [0, 0, 0, 0]]
```

The zeros at `(1, 1)` and `(2, 3)` clear rows 1 and 2 and columns 1 and 3. Only `5` and `8` in
row 0 survive.

**Example 3**

```
Input:  matrix = [[7, 3, 0],
                  [2, 1, 6],
                  [0, 4, 9],
                  [5, 8, 2]]
Output: [[0, 0, 0],
         [0, 1, 0],
         [0, 0, 0],
         [0, 8, 0]]
```

One zero is in the top row and one in the left column. Rows 0 and 2 and columns 0 and 2 are
cleared, leaving `1` and `8`.

**Constraints**

- `m == len(matrix)`, `n == len(matrix[i])`
- `1 <= m, n <= 200`
- `-10^9 <= matrix[i][j] <= 10^9`
