A robot stands on the top-left cell of a grid with `m` rows and `n` columns. Each move takes it
one cell to the right or one cell down; it can never move left or up. Return the number of
different routes that take the robot to the bottom-right cell.

Two routes are different if they visit a different sequence of cells.

**Example 1**

```
Input:  m = 3, n = 4
Output: 10
```

Every route makes 2 moves down and 3 moves right, in some order. There are 10 orders, such as
right, down, right, down, right:

```grid
S _ _ _
_ _ _ _
_ _ _ F
path: 0,0 0,1 1,1 1,2 2,2 2,3
caption: one of the 10 routes from S to F
```

**Example 2**

```
Input:  m = 1, n = 6
Output: 1
```

With a single row, the only route is five moves to the right.

**Example 3**

```
Input:  m = 4, n = 2
Output: 4
```

The one move to the right can happen on any of the 4 rows.

**Constraints**

- `1 <= m, n <= 100`
- The answer is at most `2 * 10^9`.
