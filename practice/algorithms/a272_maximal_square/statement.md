You are given a grid `matrix` of `m` rows and `n` columns, where every cell holds the string `"0"`
or `"1"`. Find the largest square made only of `"1"` cells, with its sides along the grid lines,
and return its **area**. If the grid has no `"1"` at all, return `0`.

**Example 1**

```
Input:  matrix = [["1", "1", "0", "1", "1"],
                  ["1", "1", "1", "1", "1"],
                  ["0", "1", "1", "1", "1"],
                  ["1", "1", "1", "1", "0"]]
Output: 9
```

Rows 1 to 3 and columns 1 to 3 are all `"1"`: a 3 × 3 square, area 9. No 4 × 4 square fits.

```grid
1 1 0 1 1
1 1 1 1 1
0 1 1 1 1
1 1 1 1 0
highlight: 1,1 1,2 1,3 2,1 2,2 2,3 3,1 3,2 3,3
caption: the largest square of 1s: 3 × 3, area 9
```

**Example 2**

```
Input:  matrix = [["0", "0"], ["0", "1"]]
Output: 1
```

A single `"1"` is a 1 × 1 square.

**Example 3**

```
Input:  matrix = [["0", "0", "0"]]
Output: 0
```

There is no `"1"`, so there is no square.

**Constraints**

- `1 <= m, n <= 300`, where `m = len(matrix)` and `n = len(matrix[0])`
- Every cell is `"0"` or `"1"`.
