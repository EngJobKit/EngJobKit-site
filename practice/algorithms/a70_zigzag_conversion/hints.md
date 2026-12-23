**Hint 1.** You don't need the two-dimensional picture. The answer only depends on which row each
character lands in; within a row, characters keep their order from `s`.

**Hint 2.** Follow the row index as you walk through `s`: 0, 1, 2, ..., `numRows - 1`, then back
down to 0, and up again. It bounces between the top and bottom rows.

**Hint 3.** Keep one list per row. For each character, append it to the current row, then move the
row index one step in the current direction, turning around when you reach row 0 or the last row.
Join the rows at the end.

**Hint 4.** Handle `numRows == 1` first: row 0 is both the top and the bottom, so the index can't
bounce (and `numRows >= len(s)` puts every character in its own row anyway). In both cases the
answer is `s`.
