You are given an `n x n` grid of integers. A row and a column form an **equal pair** if they hold
the same values in the same order, reading the row left to right and the column top to bottom.

Return the number of pairs `(r, c)` such that row `r` and column `c` are equal. Every
combination counts on its own: if two identical rows both equal the same column, that is two
pairs.

**Example 1**

```
Input:  grid = [[2, 7, 4],
                [7, 1, 9],
                [4, 9, 5]]
Output: 3
```

The grid is symmetric across its main diagonal, so each row equals the column with the same
index: row 0 and column 0 are both `[2, 7, 4]`, and likewise for 1 and 2.

**Example 2**

```
Input:  grid = [[1, 2, 1],
                [2, 2, 2],
                [1, 2, 1]]
Output: 5
```

Rows 0 and 2 are both `[1, 2, 1]`, and so are columns 0 and 2: that gives four pairs. Row 1 and
column 1 are both `[2, 2, 2]`: one more.

**Example 3**

```
Input:  grid = [[5, 1, 5],
                [9, 3, 1],
                [2, 8, 5]]
Output: 1
```

Only row 0 and column 2 match: both are `[5, 1, 5]`.

```grid
collabels: 0 1 2
rowlabels: 0 1 2
5 1 5
9 3 1
2 8 5
highlight: 0,0 0,1 0,2
caption: row 0, left to right: 5 1 5
---
collabels: 0 1 2
rowlabels: 0 1 2
5 1 5
9 3 1
2 8 5
highlight: 0,2 1,2 2,2
caption: column 2, top to bottom: 5 1 5
```

**Constraints**

- `n == len(grid) == len(grid[i])`
- `1 <= n <= 200`
- `1 <= grid[i][j] <= 10^5`
