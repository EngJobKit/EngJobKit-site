## Understand the problem

A walk starts in the top-left corner, ends in the bottom-right one, and only ever steps right or
down. We add up every cell it visits and want the smallest total. Only the total is returned.

Every walk in an `m × n` grid makes exactly `m - 1` steps down and `n - 1` steps right, in some
order, so every walk visits the same number of cells, `m + n - 1`. Walks differ only in *which*
cells they visit.

| `grid` | Answer | Cheapest walk |
|---|---|---|
| `[[2, 1, 7, 3], [4, 8, 9, 1], [3, 1, 2, 2]]` | 14 | down, down, right, right, right |
| `[[4, 0, 7]]` | 11 | one row: the only walk |
| `[[5, 9], [0, 3]]` | 8 | down onto the 0, then right |
| `[[7]]` | 7 | start and end are the same cell |
| `[[1, 1, 1], [9, 9, 1], [9, 9, 1]]` | 5 | along the top, then down the right edge |

Edge cases: a single row or column has exactly one walk, and a single cell is both start and end,
so it counts once. Values can be 0 but never negative.

## The greedy walk fails

The obvious idea is to step onto whichever neighbor, right or down, is cheaper. On Example 1 the
first step right costs 1 and down costs 4, so greedy goes right, and then every way forward
crosses a 7 or an 8:

```grid
2 1 7 3
4 8 9 1
3 1 2 2
path: 0,0 0,1 0,2 0,3 1,3 2,3
caption: greedy: 2 + 1 + 7 + 3 + 1 + 2 = 16
---
2 1 7 3
4 8 9 1
3 1 2 2
path: 0,0 1,0 2,0 2,1 2,2 2,3
caption: best: 2 + 4 + 3 + 1 + 2 + 2 = 14, after a worse-looking first step
```

A cheap step now can lead into an expensive region later, so we have to weigh whole walks
([greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).

## Brute force: try every walk

Think backwards from the goal. The last step into cell `(r, c)` came from the cell above,
`(r - 1, c)`, or from the cell to the left, `(r, c - 1)`. So the cheapest walk to `(r, c)` is the
cell's own cost plus the cheaper of the cheapest walks to those two:

```python
def cheapest(r: int, c: int) -> int:
    if r == 0 and c == 0:
        return grid[0][0]  # the start: nothing before it
    options = []
    if r > 0:
        options.append(cheapest(r - 1, c))  # came from above
    if c > 0:
        options.append(cheapest(r, c - 1))  # came from the left
    return grid[r][c] + min(options)


answer = cheapest(len(grid) - 1, len(grid[0]) - 1)
```

This is correct, but it follows every walk separately. There are `C(m + n - 2, m - 1)` walks
(choose which of the steps go down): 10 for Example 1, but about 10^58 for a 100 × 100 grid. The
calls repeat all the time. Here are the first levels for Example 1's 3 × 4 grid: `cheapest(1, 2)`
is asked twice already, and each time its whole subtree is explored again.

```mermaid
flowchart TD
  A["cheapest(2, 3)"] -->|from above| B["cheapest(1, 3)"]
  A -->|from the left| C["cheapest(2, 2)"]
  B -->|from above| D["cheapest(0, 3)"]
  B -->|from the left| E["cheapest(1, 2)"]
  C -->|from above| F["cheapest(1, 2)"]
  C -->|from the left| G["cheapest(2, 1)"]
  class E,F warn
```

## The key insight: one answer per cell

The cheapest walk to `(r, c)` doesn't depend on how you got to the cell before it, only on which
cell that was. So there are only `m × n` different questions, one per cell, and each has a
two-way answer: the memo key is the cell
([two sequences and grids](#/algo/learn/dynamic-programming/two-sequences-and-grids)). Memoizing
`cheapest(r, c)` already gives O(m × n).

Better still, fill a table `dp[r][c]` directly. Each cell needs the cell above and the cell to
its left, so going row by row, left to right, always has both ready
([bottom-up tables](#/algo/learn/dynamic-programming/bottom-up-tables)). The first row can only be
entered from the left and the first column only from above, so they are running sums. For
Example 1:

```grid
2 3 10 13
6 _ _ _
9 _ _ _
caption: the first row and column are running sums: one way into each cell
---
2 3 10 13
6 11 19 14
9 _ _ _
highlight: 1,1 0,1 1,0
caption: dp[1][1] = 8 + min(3, 6) = 11
---
2 3 10 13
6 11 19 14
9 10 12 14
highlight: 1,3 2,2 2,3
path: 0,0 1,0 2,0 2,1 2,2 2,3
caption: dp[2][3] = 2 + min(14, 12) = 14; walk back via the smaller neighbor
```

The last frame also shows how to recover the walk itself: from the goal, step back to whichever
of the two neighbors has the smaller value.

## Saving space: one row is enough

Row `r` of the table reads only row `r - 1`. So keep a single array `cost` of length `n` and
update it in place, left to right. When we reach column `c` in row `r`:

- `cost[c]` hasn't been overwritten yet, so it still holds the value for the cell **above**;
- `cost[c - 1]` was just overwritten, so it holds the value for the cell to the **left**.

```array
label: cost
values: 2 3 10 13
caption: after row 0
---
label: cost
values: 6 11 10 13
pointers: c=2
highlight: 1 2
caption: row 1, c = 2: 9 + min(10 above, 11 left) = 19
---
label: cost
values: 9 10 12 14
caption: after row 2: cost[-1] = 14
```

## The solution

```solution
```

Why it's correct: every walk to `(r, c)` other than the start ends with a step from `(r - 1, c)`
or `(r, c - 1)`, and the part before that step is itself a walk to that cell. The cheapest walk
to `(r, c)` therefore uses the cheapest walk to one of them, and the formula takes the better
one. Cells are filled only after both of their predecessors, so by induction every value is
final when it is read.

The virtual row of `[0, inf, inf, ...]` handles the borders without special cases: the start
costs `0 + grid[0][0]`, the rest of row 0 gets `min(inf, left)`, which is the left neighbor, and
column 0 adds to the value above it. Java and C++ have no convenient infinity in `int`, so their
versions fill row 0 as running sums first instead.

## Complexity

- **Time: O(m × n).** Every cell is handled once with O(1) work: 40,000 cells for a 200 × 200
  grid.
- **Space: O(n)** for the one row. The full table, or a memo, would take O(m × n), and top-down
  recursion adds up to `m + n` frames of call stack.

## Pitfalls and variations

- **Greedy steps** fail, as Example 1 shows. Test any "obvious" rule on a small grid first.
- **Negative indexes in Python.** In the first column, `cost[c - 1]` with `c = 0` is `cost[-1]`,
  the last element, not an error. That's why the inner loop starts at column 1.
- **Overwriting `grid`** as the table gives O(1) extra space, but it changes the caller's data. Say
  so and ask before doing it.
- **Return the walk**: keep the full table and walk back from the goal toward the smaller
  neighbor, as in the last table above.
- **Count the walks** instead of pricing them: add instead of `min`. With blocked cells, that's
  [Unique Paths II](#/algo/problem/a269_unique_paths_ii).
- **Most valuable walk** (collect the most coins): the same table with `max`.
- **Negative costs** are fine here: walks only go right and down, so there are no cycles and the
  fill order still works.
- **Moves in all four directions**: cells no longer have a fill order, because a cheap walk may
  go up or left. That's a shortest-path problem: Dijkstra's algorithm for non-negative costs, or
  [BFS](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) when every step costs the same.
