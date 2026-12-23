You are given `points`, a list of distinct points on a plane, where `points[i] = [x, y]` has
whole-number coordinates. Return the largest number of these points that lie on one straight line.

**Example 1**

```
Input:  points = [[1, 0], [0, 2], [2, 1], [3, 2], [4, 3], [2, 4]]
Output: 4
```

(1, 0), (2, 1), (3, 2) and (4, 3) lie on the line y = x - 1. No other line passes through more
than two of the points.

```grid
rowlabels: 4 3 2 1 0
collabels: 0 1 2 3 4
_ _ • _ _
_ _ _ _ •
• _ _ • _
_ _ • _ _
_ • _ _ _
highlight: 4,1 3,2 2,3 1,4
path: 4,1 3,2 2,3 1,4
caption: rows are y, columns are x: four points on y = x - 1
```

**Example 2**

```
Input:  points = [[-1, 2], [3, -1], [3, 0], [0, 0], [3, 4]]
Output: 3
```

The three points with x = 3 lie on a vertical line, which has no slope.

```grid
rowlabels: 4 3 2 1 0 -1
collabels: -1 0 1 2 3
_ _ _ _ •
_ _ _ _ _
• _ _ _ _
_ _ _ _ _
_ • _ _ •
_ _ _ _ •
highlight: 0,4 4,4 5,4
path: 0,4 5,4
caption: the line x = 3 holds three points
```

**Example 3**

```
Input:  points = [[4, 7], [-3, -1]]
Output: 2
```

Any two points lie on a line.

**Constraints**

- `1 <= len(points) <= 500`
- `points[i] == [x, y]`, with `-10^4 <= x, y <= 10^4`
- No two points are the same.
