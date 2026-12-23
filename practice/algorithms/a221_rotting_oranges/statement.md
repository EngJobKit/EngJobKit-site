A crate of oranges is an `m x n` grid where each cell holds:

- `0`: an empty cell,
- `1`: a fresh orange,
- `2`: a rotten orange.

Every minute, each fresh orange directly above, below, left or right of a rotten orange turns
rotten. All of them turn at the same time: an orange that rots during a minute starts spreading
the rot only in the next minute.

Return the number of minutes until no fresh orange is left. If some fresh orange can never rot,
return `-1`. If there are no fresh oranges to begin with, the answer is `0`.

**Example 1**

```
Input:  grid = [[1, 1, 0, 2],
                [0, 1, 1, 1],
                [1, 1, 0, 0]]
Output: 5
```

The rot starts in the top-right corner and works its way along the oranges to the far left
column. The two oranges on the left are the last to go, at minute 5.

```grid
5 4 _ 0
_ 3 2 1
5 4 _ _
highlight: 0,3
caption: the minute each orange turns rotten (_ is an empty cell)
```

**Example 2**

```
Input:  grid = [[2, 1, 1, 1, 2]]
Output: 2
```

Both ends rot inwards at once: the second and fourth oranges at minute 1, the middle one at
minute 2.

**Example 3**

```
Input:  grid = [[2, 0, 1],
                [1, 0, 1]]
Output: -1
```

The orange below the rotten one goes at minute 1, but the column of empty cells cuts off the two
on the right for good.

**Constraints**

- `m == grid.length` and `n == grid[i].length`
- `1 <= m, n <= 100`
- Every `grid[i][j]` is `0`, `1` or `2`.
