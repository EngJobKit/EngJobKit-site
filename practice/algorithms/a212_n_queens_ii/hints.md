**Hint 1.** This is the [N-Queens](#/algo/problem/a211_n_queens) search: one queen per row, placed
row by row, skipping any square whose column or diagonal is taken. But only the number of
placements is needed, so nothing has to be written out.

**Hint 2.** Make the recursive function return a count: the number of ways to fill the rows from
`row` down, given the queens above. A full board counts 1, and otherwise the count is the sum of
the counts for each safe column in this row.

**Hint 3.** The three sets of taken lines hold small numbers, so each fits in one integer, one bit
per column. For the diagonals, store only the columns they reach *in the current row*. One row
further down, a diagonal going down to the right reaches one column further right, so that whole
mask shifts by one place; the other diagonal mask shifts the other way.

**Hint 4.** The safe columns are `free = ~(cols | down | up) & ((1 << n) - 1)`. Take them one at a
time with `bit = free & -free` (the lowest set bit), recurse with `cols | bit`,
`(down | bit) << 1` and `(up | bit) >> 1`, and clear `bit` from `free`. The masks are passed as
arguments, so there is nothing to undo.
