`grid` is an `n x n` map of a flooded valley: `grid[r][c]` is the elevation of the square in row
`r`, column `c`. The elevations are all different, and are exactly the numbers `0` to `n² - 1` in
some order.

Rain is falling, and at time `t` the water stands at depth `t` everywhere. You can swim from a
square to one of its four neighbours (up, down, left, right) when **both** squares have an
elevation of at most `t`. Swimming is instantaneous: at time `t` you can cover any distance, as
long as every square on the way is under water.

You start at the top-left square `(0, 0)` at time 0. Return the earliest time at which you can
reach the bottom-right square `(n - 1, n - 1)`.

**Example 1**

```
Input:  grid = [[0, 3],
                [2, 1]]
Output: 2
```

At time 2 the squares 0, 2 and 1 are all under water, so you can swim down and then right. Going
right first would need the 3.

**Example 2**

```
Input:  grid = [[0, 7, 6],
                [1, 8, 5],
                [2, 3, 4]]
Output: 4
```

Down the left column and along the bottom row, the highest square is 4, the corner itself.

```grid
0 7 6
1 8 5
2 3 4
path: 0,0 1,0 2,0 2,1 2,2
caption: the highest square on this route is 4
```

**Example 3**

```
Input:  grid = [[0, 1, 2, 3],
                [14, 15, 9, 13],
                [5, 6, 7, 8],
                [10, 11, 12, 4]]
Output: 9
```

Row 1 is a wall between you and the corner. Its lowest square is the 9, so you can't get through
before time 9, and at time 9 the route through it is open all the way.

```grid
0 1 2 3
14 15 9 13
5 6 7 8
10 11 12 4
path: 0,0 0,1 0,2 1,2 2,2 2,3 3,3
highlight: 1,2
caption: cross the wall at its lowest point, 9
```

**Constraints**

- `n == len(grid) == len(grid[i])`
- `1 <= n <= 100`
- The values of `grid` are the numbers `0` to `n² - 1`, each exactly once.
