You are given an `m x n` grid of integers, `matrix`, with two properties:

- Each row is sorted in non-decreasing order, left to right.
- The first value of each row is greater than the last value of the row above it.

Given an integer `target`, return `True` if it appears anywhere in `matrix`, and `False`
otherwise.

Your algorithm must run in O(log(m · n)) time.

**Example 1**

```
Input:  matrix = [[2, 4, 7, 9], [11, 15, 18, 21], [25, 28, 33, 40]], target = 18
Output: True
```

```grid
2 4 7 9
11 15 18 21
25 28 33 40
highlight: 1,2
caption: 18 is in row 1, column 2
```

**Example 2**

```
Input:  matrix = [[2, 4, 7, 9], [11, 15, 18, 21], [25, 28, 33, 40]], target = 10
Output: False
```

10 would fall between the end of row 0 (9) and the start of row 1 (11), but it isn't there.

**Example 3**

```
Input:  matrix = [[-6], [-1], [4], [9]], target = -1
Output: True
```

A single column: each row holds one value.

**Constraints**

- `m == len(matrix)`, `n == len(matrix[i])`
- `1 <= m, n <= 100`
- `-10^4 <= matrix[i][j], target <= 10^4`
