You are given a list of points on a plane, where `points[i] = [x_i, y_i]`, and an integer `k`.
Return the `k` points closest to the origin `(0, 0)`, in any order.

Distance is the usual straight-line (Euclidean) distance: the point `[x, y]` is
`sqrt(x² + y²)` away from the origin.

The answer is always unique: every point in the answer is strictly closer to the origin than every
point left out. Points can repeat; a repeated point counts once for each time it appears.

**Example 1**

```
Input:  points = [[1, 3], [-2, 2], [4, -1]], k = 1
Output: [[-2, 2]]
```

The squared distances are 1 + 9 = 10, 4 + 4 = 8 and 16 + 1 = 17, so `[-2, 2]` is the closest.

**Example 2**

```
Input:  points = [[3, 3], [5, -1], [-2, 4], [0, 1]], k = 2
Output: [[0, 1], [3, 3]]
```

The squared distances are 18, 26, 20 and 1. The two smallest belong to `[0, 1]` and `[3, 3]`.
`[[3, 3], [0, 1]]` is also accepted.

```grid
collabels: -2 -1 0 1 2 3 4 5
rowlabels: 4 3 2 1 0 -1
20 . . . . . . .
. . . . . 18 . .
. . . . . . . .
. . 1 . . . . .
. . O . . . . .
. . . . . . . 26
highlight: 3,2 1,5
caption: Example 2: each point is labelled with x² + y²; O is the origin
```

**Example 3**

```
Input:  points = [[-5, 0], [0, 5], [3, 4], [6, 1]], k = 3
Output: [[-5, 0], [0, 5], [3, 4]]
```

The first three points are all exactly 5 away; `[6, 1]` is farther. Ties are fine as long as they
don't straddle the cut.

**Constraints**

- `1 <= k <= len(points) <= 10^4`
- `-10^4 <= x_i, y_i <= 10^4`
- The answer is unique.
