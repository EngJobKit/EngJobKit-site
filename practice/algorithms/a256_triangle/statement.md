`triangle` is a list of rows: row `i` holds `i + 1` integers. A path starts at the single number
in row 0 and moves down one row at a time until it reaches the last row. From index `j` in one
row it can move to index `j` or index `j + 1` in the row below.

Return the smallest possible sum of the numbers on such a path.

**Example 1**

```
Input:  triangle = [[3], [6, 2], [5, 9, 4], [1, 8, 7, 2]]
Output: 11
```

The path `3 → 2 → 4 → 2` adds up to 11.

```grid
3 _ _ _
6 2 _ _
5 9 4 _
1 8 7 2
path: 0,0 1,1 2,2 3,3
caption: rows drawn left-aligned: each step goes straight down or down-right
```

**Example 2**

```
Input:  triangle = [[1], [2, 3], [8, 9, 1], [9, 9, 9, 1]]
Output: 6
```

`1 → 3 → 1 → 1`. Taking the cheaper number at each step (`1 → 2 → 8 → 9`) costs 20: the 2 leads
only to expensive numbers.

**Example 3**

```
Input:  triangle = [[-5]]
Output: -5
```

A single row: the path is just that number.

**Constraints**

- `1 <= len(triangle) <= 200`
- `len(triangle[i]) == i + 1`
- `-10^4 <= triangle[i][j] <= 10^4`

**Follow-up:** can you use only O(n) extra space, where `n` is the number of rows?
