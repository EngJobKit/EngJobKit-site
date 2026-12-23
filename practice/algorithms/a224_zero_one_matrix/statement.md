You are given an `m x n` matrix `mat` of `0`s and `1`s. For every cell, find the distance to the
**nearest `0`**, and return those distances as a matrix of the same shape.

Distance is counted in steps between cells that share an edge (up, down, left or right), and any
cell can be stepped through, `0` or `1`. A cell holding `0` has distance 0.

**Example 1**

```
Input:  mat = [[1, 1, 1],
               [1, 0, 1],
               [1, 1, 1]]
Output:       [[2, 1, 2],
               [1, 0, 1],
               [2, 1, 2]]
```

The only 0 is in the middle. The cells beside it are one step away, and the corners two.

**Example 2**

```
Input:  mat = [[0, 1, 1, 1],
               [1, 1, 1, 0]]
Output:       [[0, 1, 2, 1],
               [1, 2, 1, 0]]
```

Each cell takes whichever 0 is closer. The 1 at `(0, 3)` is one step from the 0 below it, though
three steps from the 0 at the start of its own row.

```grid
0 1 2 1
1 2 1 0
highlight: 0,0 1,3
caption: each cell's distance to the nearer of the two 0s
```

**Example 3**

```
Input:  mat = [[1, 0, 1, 1, 1]]
Output:       [[1, 0, 1, 2, 3]]
```

**Constraints**

- `m == mat.length` and `n == mat[i].length`
- `1 <= m, n <= 100`
- Every `mat[i][j]` is `0` or `1`, and there is at least one `0`.
