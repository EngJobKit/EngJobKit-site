An image is an `m x n` grid of integers, where `image[r][c]` is the colour of the pixel in row
`r`, column `c`. You are given a starting pixel `(sr, sc)` and a new colour `color`.

Perform a **flood fill**, like a paint bucket tool: recolour the starting pixel to `color`, and
also every pixel connected to it through pixels of the starting pixel's original colour. Two
pixels are connected when they share an edge (up, down, left or right), not just a corner.

Return the image after the fill. You may change `image` in place and return it.

**Example 1**

```
Input:  image = [[3, 3, 0, 1],
                 [3, 0, 3, 1],
                 [3, 3, 3, 1]], sr = 0, sc = 1, color = 5
Output: [[5, 5, 0, 1],
         [5, 0, 5, 1],
         [5, 5, 5, 1]]
```

The fill starts on a 3 and spreads through every 3 it can reach: round the left side, along the
bottom and up to the 3 in the middle of the right half. The 0s and 1s stop it.

```grid
3 3 0 1
3 0 3 1
3 3 3 1
highlight: 0,1
path: 0,1 0,0 1,0 2,0 2,1 2,2 1,2
caption: from (0, 1), the fill reaches seven pixels of colour 3
```

**Example 2**

```
Input:  image = [[2, 0],
                 [0, 2]], sr = 0, sc = 0, color = 7
Output: [[7, 0],
         [0, 2]]
```

The two 2s touch only at a corner, so the fill doesn't reach the bottom-right one.

**Example 3**

```
Input:  image = [[4, 4],
                 [4, 1]], sr = 1, sc = 0, color = 4
Output: [[4, 4],
         [4, 1]]
```

The starting pixel already has the new colour, so nothing changes.

**Constraints**

- `m == image.length` and `n == image[i].length`
- `1 <= m, n <= 50`
- `0 <= image[i][j], color < 2^16`
- `0 <= sr < m` and `0 <= sc < n`
