## Understand the problem

Count the paths from the top-left cell to the bottom-right cell that move only right or down and
never enter a cell holding 1. Only the number is returned.

| `obstacleGrid` | Answer | Why |
|---|---|---|
| `[[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]` | 4 | 10 paths without the obstacle, 6 through it |
| `[[0, 1, 0], [0, 1, 0], [0, 0, 0]]` | 1 | down the left side, then along the bottom |
| `[[0, 0], [0, 1]]` | 0 | the goal is blocked |
| `[[1, 0], [0, 0]]` | 0 | the start is blocked |
| `[[0]]` | 1 | already there: the empty path counts |
| `[[0, 1, 0, 0], [0, 0, 0, 0]]` | 1 | the top row is cut off after the obstacle |

Edge cases: a blocked start or goal gives 0, a single open cell gives 1, and a single row or
column has one path if it has no obstacle and none otherwise.

Without obstacles there's a formula: every path is `m - 1` moves down and `n - 1` moves right in
some order, so there are `C(m + n - 2, m - 1)` of them (10 for a 3 × 4 grid). With obstacles we
could subtract the paths through each one, but paths through two obstacles get subtracted twice,
and fixing that by inclusion-exclusion gets out of hand quickly. Counting cell by cell is
simpler.

## Brute force: follow every path

The robot's last move into cell `(r, c)` comes from the cell above or the cell to the left. Those
are two different groups of paths, so the counts add up:

```python
def paths(r: int, c: int) -> int:
    if r < 0 or c < 0 or obstacleGrid[r][c] == 1:
        return 0  # off the grid, or blocked: no path ends here
    if r == 0 and c == 0:
        return 1  # the start: the empty path
    return paths(r - 1, c) + paths(r, c - 1)


answer = paths(len(obstacleGrid) - 1, len(obstacleGrid[0]) - 1)
```

The answer is built by adding 1s at the start cell, so the recursion makes at least as many calls
as there are paths. An open 17 × 18 grid already has 1,166,803,110 paths, and a 100 × 100 grid can
have up to 2 × 10^9 within the constraints: billions of calls. Yet the calls repeat endlessly,
because there are only `m × n` different cells to ask about.

## The key insight: one count per cell

The number of paths to `(r, c)` doesn't depend on anything but the cell. So compute each count
once, in a table `ways[r][c]`. Each cell needs the cell above and the cell to its left, so fill
row by row, left to right
([bottom-up tables](#/algo/learn/dynamic-programming/bottom-up-tables), and
[grid paths](#/algo/learn/dynamic-programming/two-sequences-and-grids) for the open-grid version):

```
ways[r][c] = 0                                  if the cell is an obstacle
ways[r][c] = ways[r - 1][c] + ways[r][c - 1]    otherwise (a missing neighbor counts 0)
ways[0][0] = 1                                  if the start is open
```

An obstacle holding 0 is the whole trick: it adds nothing to the cells after it, so every path
through it disappears automatically. For Example 1:

```grid
1 1 1 1
1 _ _ _
1 _ _ _
caption: the first row and column: one path each, straight along the edge
---
1 1 1 1
1 2 0 1
1 _ _ _
highlight: 1,2 1,3
caption: the obstacle holds 0, so the cell after it gets only the 1 from above
---
1 1 1 1
1 2 0 1
1 3 3 4
highlight: 1,3 2,2 2,3
caption: the goal: 1 from above + 3 from the left = 4
```

## Watch the first row and column

The open-grid version starts by filling the first row and column with 1s, since there's exactly
one way along an edge. With obstacles that's wrong: a cell to the right of an obstacle in row 0
can only be reached from the left, *through* the obstacle, so it has 0 paths. The same holds below
an obstacle in column 0. Here is `[[0, 1, 0, 0], [0, 0, 0, 0]]`:

```grid
1 0 1 1
1 1 2 3
highlight: 0,2 0,3 1,3
caption: wrong: the top row was set to 1s first, and the answer comes out 3
---
1 0 0 0
1 1 1 1
highlight: 0,2 0,3 1,3
caption: right: nothing gets past the obstacle on the top row; the answer is 1
```

The simplest way to avoid the bug is not to special-case the edges at all: treat cells outside
the grid as 0, and use the same rule everywhere.

## The solution: one row of counts

Row `r` reads only row `r - 1`. So keep one array, `ways`, of length `n`, and update it in place
from left to right. Before `ways[c]` is updated it still holds the count for the cell **above**,
and `ways[c - 1]` already holds the count for the cell to the **left**, so the update is just
`ways[c] += ways[c - 1]`, or `ways[c] = 0` on an obstacle. Setting `ways[0] = 1` before the first
row acts like a virtual row above the grid with a single path coming into the start.

```solution
```

Why it's correct: every path to an open cell ends with a move from above or from the left, and
the two groups don't overlap, so the count is their sum; an obstacle ends no path, so its count
is 0. Each cell is computed after both of its predecessors, so by induction every count is exact.
A blocked start needs no special case: its count is set to 0 before anything reads it, and every
count after it is a sum of zeros.

## Complexity

- **Time: O(m × n).** One pass over the cells: at most 10,000.
- **Space: O(n)** for the one row. A full table or a memo would take O(m × n), and the memoized
  recursion adds up to `m + n` frames of call stack.

## Pitfalls and variations

- **First row and column set to 1** before looking at obstacles: the classic bug shown above.
- **A blocked start or goal.** Both give 0. Setting the start's count to 1 and then skipping cell
  `(0, 0)` in the loop would count paths that begin on an obstacle.
- **Overflow.** Counts grow very fast: an open 100 × 100 grid has about 2.3 × 10^58 paths. The
  constraints promise every count here fits in 32 bits. Without that promise, use 64-bit integers
  (they last up to about a 34 × 34 open grid), Python's unbounded `int`, or count modulo a prime,
  which is what such problems usually ask for.
- **Reusing `obstacleGrid` as the table** saves the array but changes the caller's data, and turns
  a 1 that means "blocked" into a count. Ask first.
- **Unique Paths** (no obstacles): the same table, or the formula `C(m + n - 2, m - 1)`, which
  `math.comb` computes directly.
- **Cheapest path instead of the number of paths**: replace the sum with a minimum, which is
  [Minimum Path Sum](#/algo/problem/a268_minimum_path_sum).
- **Moves in four directions, visiting every open cell exactly once**: no fill order any more, and
  the count depends on which cells were visited. That's a backtracking search over the grid, not
  this DP.
