**Hint 1.** Checking every square from every cell works but repeats a lot: a 5 × 5 square of 1s
contains four 4 × 4 squares, each checked cell by cell again. Think about what a square ending at a
cell says about its neighbors.

**Hint 2.** Let `side[r][c]` be the side of the largest all-1 square whose **bottom-right** corner
is `(r, c)`. If that square has side `s`, then the cells above, to the left and diagonally up-left
each end a square of side at least `s - 1`.

**Hint 3.** It works the other way too: `side[r][c] = 1 + min(side[r - 1][c], side[r][c - 1],
side[r - 1][c - 1])` for a `"1"` cell, and 0 for a `"0"` cell. The smallest of the three
neighbors is what limits the square. The answer is the largest side, squared.

**Hint 4.** Fill row by row, left to right. Each row reads only the row above, so one array of
length `n + 1` (a zero column on the left saves bounds checks) is enough, plus one variable to
remember the up-left value before it is overwritten.
