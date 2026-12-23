**Hint 1.** Always stepping onto the cheaper neighbor fails on Example 1: the cheap first step
leads into the expensive middle. You need to account for the whole walk, not the next step.

**Hint 2.** Look at the last step. Every walk reaches cell `(r, c)` from the cell above it or the
cell to its left. So the cheapest cost to reach `(r, c)` is `grid[r][c]` plus the cheaper of the
cheapest costs to reach those two cells.

**Hint 3.** The first row can only be reached from the left, and the first column only from above,
so they are running sums. Fill the rest row by row, left to right: both cells a cell needs are
already done.

**Hint 4.** Each row reads only the row above it, so one array of length `n` is enough: before
you overwrite `cost[c]` it still holds the value from the row above, and `cost[c - 1]` already
holds the value to the left. O(m × n) time, O(n) space.
