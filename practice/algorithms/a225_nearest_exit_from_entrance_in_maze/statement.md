A maze is an `m x n` grid where `"."` is an empty cell and `"+"` is a wall. You stand at
`entrance = [row, col]`, which is an empty cell. Each step moves you one cell up, down, left or
right, into an empty cell; you can't walk into walls or off the grid.

An **exit** is an empty cell on the border of the maze (the first or last row, or the first or
last column). The entrance itself **does not count** as an exit, even if it is on the border.

Return the number of steps on the shortest path from the entrance to the nearest exit, or `-1` if
no exit can be reached.

**Example 1**

```
Input:  maze = [["+", ".", "+", "+", "+"],
                ["+", ".", ".", ".", "+"],
                ["+", "+", "+", ".", "+"],
                ["+", ".", ".", ".", "."],
                ["+", "+", "+", "+", "+"]],
        entrance = [2, 3]
Output: 2
```

There are two exits: `(0, 1)` at the top, four steps away, and `(3, 4)` on the right edge, two
steps away (down, then right).

```grid
+ E + + +
+ . . . +
+ + + S +
+ . . . E
+ + + + +
highlight: 2,3
path: 2,3 3,3 3,4
caption: S is the entrance and E an exit: the right-hand exit is 2 steps away
```

**Example 2**

```
Input:  maze = [["+", "+", "+", "+"],
                [".", ".", ".", "+"],
                ["+", "+", ".", "+"],
                ["+", "+", ".", "+"]],
        entrance = [1, 0]
Output: 4
```

The entrance is on the left edge, but it isn't an exit. The only exit is at the bottom, `(3, 2)`:
right twice, then down twice.

**Example 3**

```
Input:  maze = [["+", "+", "+", "+"],
                ["+", ".", ".", "+"],
                ["+", "+", "+", "+"]],
        entrance = [1, 2]
Output: -1
```

The two empty cells are walled in, and neither is on the border.

**Constraints**

- `m == maze.length` and `n == maze[i].length`
- `1 <= m, n <= 100`
- Every `maze[i][j]` is `"."` or `"+"`.
- `entrance.length == 2`, `0 <= entrance[0] < m`, `0 <= entrance[1] < n`, and the entrance is an
  empty cell.
