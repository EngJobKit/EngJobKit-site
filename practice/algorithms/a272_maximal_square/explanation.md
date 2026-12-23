## Understand the problem

We want the biggest square block of `"1"` cells, aligned with the grid, and we return its area,
the side squared. The cells are strings, `"0"` and `"1"`, not numbers.

| `matrix` (rows) | Answer | Why |
|---|---|---|
| `11011`, `11111`, `01111`, `11110` | 9 | a 3 × 3 square in rows 1 to 3, columns 1 to 3 |
| `00`, `01` | 1 | one `"1"` is a 1 × 1 square |
| `000` | 0 | no `"1"` at all |
| `00000`, `01111`, `01111`, `00000` | 4 | a 2 × 4 rectangle holds only a 2 × 2 square |
| `011`, `111`, `111` | 4 | the missing corner rules out 3 × 3 |

Edge cases: a grid with no `"1"` gives 0, any `"1"` gives at least 1, and a single row or column
can never do better than 1.

## Brute force: grow a square from every cell

Treat each `"1"` as the top-left corner of a square and grow it one step at a time. Going from
side `s` to `s + 1` adds one new row at the bottom and one new column on the right, so only those
`2s + 1` cells need checking. Stop at the first `"0"` or at the edge of the grid.

```python
best = 0
for r in range(rows):
    for c in range(cols):
        if matrix[r][c] != "1":
            continue
        s = 1
        while r + s < rows and c + s < cols:
            if "0" in matrix[r + s][c : c + s + 1]:  # the new bottom row
                break
            if any(matrix[i][c + s] == "0" for i in range(r, r + s)):  # the new right column
                break
            s += 1
        best = max(best, s)
answer = best * best
```

On a grid that is mostly 1s, almost every cell grows a large square, and growing to side `s`
costs about `s²` checks. That's **O(m × n × min(m, n)²)**: for a 300 × 300 grid of 1s, hundreds
of millions of checks. With 2D prefix sums each square can be checked in O(1), which brings it
down to O(m × n × min(m, n)), still 9 million squares at the limits. The waste is that
overlapping squares are checked again and again: a 5 × 5 block of 1s contains four 4 × 4 blocks,
nine 3 × 3 blocks, and so on, and each is checked from scratch.

## The key insight: the largest square ending at each cell

Anchor squares at their **bottom-right** corner instead. Let `side[r][c]` be the side of the
largest all-1 square whose bottom-right corner is `(r, c)`, with 0 for a `"0"` cell. Then:

```
side[r][c] = 1 + min(side[r - 1][c], side[r][c - 1], side[r - 1][c - 1])   if matrix[r][c] == "1"
```

Why three neighbors, and why the minimum? A square of side `s` ending at `(r, c)` contains a
square of side `s - 1` ending at the cell above it, one ending at the cell to its left, and one
ending at the cell up-left. Conversely, if all three of those neighbors end squares of side at
least `t`, those three squares together with the cell itself cover a square of side `t + 1`.
Here is the cell in the bottom row of Example 1 whose three neighbors are all 2:

```grid
1 1 0 1 1
1 1 1 1 1
0 1 1 1 1
1 1 1 1 0
highlight: 1,1 1,2 2,1 2,2
caption: up-left: a 2 × 2 square ends at (2, 2)
---
1 1 0 1 1
1 1 1 1 1
0 1 1 1 1
1 1 1 1 0
highlight: 1,2 1,3 2,2 2,3
caption: above: a 2 × 2 square ends at (2, 3)
---
1 1 0 1 1
1 1 1 1 1
0 1 1 1 1
1 1 1 1 0
highlight: 2,1 2,2 3,1 3,2
caption: left: a 2 × 2 square ends at (3, 2)
---
1 1 0 1 1
1 1 1 1 1
0 1 1 1 1
1 1 1 1 0
highlight: 1,1 1,2 1,3 2,1 2,2 2,3 3,1 3,2 3,3
caption: together with (3, 3) itself they cover a 3 × 3 square: 1 + min(2, 2, 2)
```

The minimum matters because the smallest neighbor is the one that stops the square from
growing. In `011`, `111`, `111`, the bottom-right cell has 2 above and 2 to the left, but only 1
up-left, because of the `"0"` in the corner. Taking the minimum of just two neighbors would claim
a 3 × 3 square that doesn't exist.

Every cell needs the cells above, left and up-left, so fill row by row, left to right
([bottom-up tables](#/algo/learn/dynamic-programming/bottom-up-tables), the same order as
[grid paths](#/algo/learn/dynamic-programming/two-sequences-and-grids)). For Example 1:

```grid
1 1 0 1 1
1 2 1 1 2
_ _ _ _ _
_ _ _ _ _
highlight: 1,1 1,4
caption: rows 0 and 1: 2s where a 2 × 2 square ends
---
1 1 0 1 1
1 2 1 1 2
0 1 2 2 2
_ _ _ _ _
highlight: 2,0 2,2
caption: a "0" holds 0; (2, 2) = 1 + min(1, 1, 2) = 2
---
1 1 0 1 1
1 2 1 1 2
0 1 2 2 2
1 1 2 3 0
highlight: 3,3
caption: (3, 3) = 1 + min(2, 2, 2) = 3: the answer is 3 × 3 = 9
```

The largest value anywhere in the table is the side of the answer.

## The solution: one row of sides

Each row reads only the row above, so one array is enough. When we reach column `c`, its slot
still holds the value from the row above, and the slot to its left already holds this row's value.
The up-left value is the one that was in the left slot *before* it was overwritten, so we save it
in a variable as we go. One extra slot on the left, always 0, stands for the cells outside the
grid, so column 0 needs no special case.

```solution
```

Why it's correct: by the argument above, the largest square ending at `(r, c)` has side exactly
`1 + min(above, left, up-left)` for a `"1"` cell, and every square in the grid ends at some cell,
so the maximum over all cells is the largest square.

What to watch for:

- **Return the area.** `best` is a side; the answer is `best * best`.
- **The cells are strings.** `row[c] == 1` is never true in Python. In Java, compare the
  character (`row[c].charAt(0) == '1'`) or use `equals`; `==` on two `String` objects compares
  references.
- **Save the up-left value before overwriting.** Reading `side[c]` for up-left after updating it
  gives the current row's value, not the one from the row above.

## Complexity

- **Time: O(m × n).** One pass, constant work per cell: 90,000 cells for a 300 × 300 grid.
- **Space: O(n)** for one row of sides. The full table is O(m × n), and overwriting the input with
  the sides would avoid both, at the cost of changing the caller's data.

## Pitfalls and variations

- **Minimum of two neighbors** instead of three misses holes in the up-left corner, as the
  missing-corner case shows.
- **Rectangles.** The rule works only for squares. The largest rectangle of 1s needs a different
  idea: treat each row as the base of a histogram of column heights and run
  [Largest Rectangle in Histogram](#/algo/problem/a54_largest_rectangle_in_histogram) on every row,
  O(m × n) in all.
- **Count all the squares of 1s**: add up every `side[r][c]`. A cell with side 3 is the corner of
  one 3 × 3, one 2 × 2 and one 1 × 1 square, so each value counts exactly the squares ending there.
- **Return where the square is**: remember the cell where `best` was set; the square spans
  `best` rows and columns up and to the left of it.
- **Integers instead of strings**: the same code, comparing with 1.
