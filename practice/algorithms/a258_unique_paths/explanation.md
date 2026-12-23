## Understand the problem

The robot needs `m - 1` moves down and `n - 1` moves right, whatever route it takes. A route is
just the order of those moves, so we are counting orders. Only the count is returned.

| `m` | `n` | Answer | Why |
|---|---|---|---|
| 3 | 4 | 10 | 2 downs and 3 rights in any order |
| 1 | 6 | 1 | one row: right, right, right, right, right |
| 4 | 2 | 4 | the single right move can happen on any of the 4 rows |
| 1 | 1 | 1 | already on the finish: the empty route counts once |
| 2 | 2 | 2 | right then down, or down then right |
| 3 | 3 | 6 | |

Two things to notice before coding. Turning the grid on its side doesn't change the answer, so
`m × n` and `n × m` give the same count. And a cell in the top row or the left column has exactly
one route, a straight line, because the robot can never come back.

## Brute force: follow every route

Look at the robot's **last** move into a cell `(r, c)`. It came either from the cell above,
`(r - 1, c)`, or from the cell to its left, `(r, c - 1)`. Every route to one of those, plus one
move, is a route to `(r, c)`, and no route arrives both ways. So:

```
paths(r, c) = paths(r - 1, c) + paths(r, c - 1)
paths(0, c) = paths(r, 0) = 1      # the top row and the left column
```

This is a "count" recursion: add up the ways of every choice, with 1 at a base case that is a
complete route.

```python
def paths(r: int, c: int) -> int:
    if r == 0 or c == 0:
        return 1  # a straight line along the top row or down the left column
    return paths(r - 1, c) + paths(r, c - 1)


answer = paths(m - 1, n - 1)
```

Here is the call tree for a 3 × 3 grid. `paths(1, 1)` is asked twice, from both of its
neighbours, and every repeat re-explores its whole subtree:

```mermaid
flowchart TD
  A["paths(2, 2)"] --> B["paths(1, 2)"]
  A --> C["paths(2, 1)"]
  B --> D["paths(0, 2) = 1"]
  B --> E["paths(1, 1)"]
  C --> F["paths(1, 1)"]
  C --> G["paths(2, 0) = 1"]
  E --> H["paths(0, 1) = 1"]
  E --> I["paths(1, 0) = 1"]
  F --> J["paths(0, 1) = 1"]
  F --> K["paths(1, 0) = 1"]
  class F,J,K warn
```

Every leaf returns 1, so the recursion adds the answer up one route at a time: about two calls per
route. A 17 × 17 grid has 601,080,390 routes, so that's over a billion calls, and the 8 × 69 grid
in the tests has almost two billion routes. The count grows exponentially with the size of the
grid.

## The key insight: a cell's count depends only on the cell

Ask the memo question: to finish `paths(r, c)`, what do I need to know about how I got here?
Nothing. The answer depends only on the cell, so the memo key is `(r, c)`
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)) and there are
only `m × n` different questions. In the
[helper plus memo](#/algo/learn/dynamic-programming/top-down-helper-plus-memo) shape:

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        return self.paths(m - 1, n - 1, {})

    def paths(self, r: int, c: int, memo: dict[tuple[int, int], int]) -> int:
        if r == 0 or c == 0:
            return 1
        if (r, c) not in memo:
            memo[(r, c)] = self.paths(r - 1, c, memo) + self.paths(r, c - 1, memo)
        return memo[(r, c)]
```

Each cell is computed once with O(1) work: **O(m × n)** time, at most 10,000 cells. The recursion
goes at most `m + n` calls deep, which is no problem.

## Bottom-up: fill the grid from the top-left corner

A cell needs only the cell above it and the cell to its left, so filling the table row by row,
left to right, has both ready in time
([grid paths](#/algo/learn/dynamic-programming/grid-paths)). For Example 1:

```grid
collabels: 0 1 2 3
rowlabels: 0 1 2
1 1 1 1
1 _ _ _
1 _ _ _
caption: the top row and the left column: one straight route each
---
collabels: 0 1 2 3
rowlabels: 0 1 2
1 1 1 1
1 2 3 _
1 _ _ _
highlight: 0,2 1,1 1,2
caption: paths(1, 2) = above + left = 1 + 2 = 3
---
collabels: 0 1 2 3
rowlabels: 0 1 2
1 1 1 1
1 2 3 4
1 3 6 10
highlight: 1,3 2,2 2,3
caption: paths(2, 3) = 4 + 6 = 10, the answer
```

The numbers in the table are Pascal's triangle turned on its side, which is a hint of the formula
further down.

## One row is enough

Row `r` reads only row `r - 1`. So keep a single list `row` and update it in place, left to right.
When we reach `row[c]` it still holds the value from the row above, and `row[c - 1]` has already
been updated to the value on its left in the current row. One addition does the whole recurrence:

```array
label: row
values: 1 1 1 1
caption: the top row
---
label: row
values: 1 2 3 4
pointers: c=2
highlight: 1 2
caption: second row, c = 2: old row[2] (above) 1 + new row[1] (left) 2 = 3
---
label: row
values: 1 3 6 10
pointers: c=3
highlight: 2 3
caption: third row, c = 3: 4 (above) + 6 (left) = 10
```

## The solution

```solution
```

Why it's correct: every route into `(r, c)` arrives from exactly one of the two neighbours, so
the sum counts each route once. The cells are filled in an order where both neighbours are
already final, so by induction every value is the true count.

## A shortcut: count the orders directly

Every route is a word of `m - 1` D's and `n - 1` R's, and every such word is a route. So the
answer is the number of ways to choose which `m - 1` of the `m + n - 2` moves go down:
`C(m + n - 2, m - 1)`. For Example 1, `C(5, 2) = 10`.

```python
def unique_paths(m: int, n: int) -> int:
    k = min(m, n) - 1  # the moves along the shorter side
    result = 1
    for i in range(1, k + 1):
        result = result * (max(m, n) - 1 + i) // i  # result is now C(max(m, n) - 1 + i, i)
    return result
```

That is O(min(m, n)) time and O(1) space. After each step `result` is itself a binomial
coefficient, so the division is always exact. In Java or C++, do this with a 64-bit `long`: the
product before the division can be up to about 200 times the answer, which overflows 32 bits.
Python's `math.comb(m + n - 2, m - 1)` does it in one call.

> **Interview tip.** Give the DP first: it's easier to justify, and it still works when the
> interviewer adds obstacles, costs or other moves. Then mention the formula as a follow-up.

## Complexity

- **Time: O(m × n)** for the table, one addition per cell; O(min(m, n)) for the formula.
- **Space: O(n)** for the single row. Putting the shorter side along the row makes it
  O(min(m, n)). The memoized recursion uses O(m × n) for the memo and O(m + n) of call stack.
- The plain recursion makes about `2 × C(m + n - 2, m - 1)` calls: exponential.

## Pitfalls and variations

- **Off by one.** There are `m - 1` moves down, not `m`. The 1 × 1 grid has one route (the empty
  one), not zero.
- **Overflow.** The table's values never exceed the answer, since a cell has at most as many
  routes as the cells below it and to its right, so 32-bit integers are safe for the DP when the
  answer fits. The formula's intermediate products are not: use 64 bits.
- **Shared rows in Python.** `[[1] * n] * m` makes `m` references to one list. Build a 2D table
  with a comprehension, or use the single row as above.
- **Obstacles** (a common follow-up): a blocked cell has 0 routes, and the rest of the recurrence
  is unchanged. In the top row, every cell after a blocked one is 0 too, so start from
  `row = [1, 0, 0, ...]` and let the loop fill it. The formula no longer applies.
- **Cheapest route** (Minimum Path Sum): each cell has a cost, and the recurrence takes the `min`
  of the two neighbours plus the cell's cost instead of the sum.
- **Diagonal moves allowed**: add a third term, `paths(r - 1, c - 1)`.
- **Moves in all four directions**: a cell no longer has a fill order, and routes can wander. The
  shortest route becomes a [BFS](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths), and
  counting every simple route is backtracking, which is exponential.
- **Huge grids**: some versions ask for the count modulo 1,000,000,007. Take the remainder after
  every addition in the DP; the formula then needs modular inverses for the division.
