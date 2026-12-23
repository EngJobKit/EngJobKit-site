**Hint 1.** The robot's last move into a cell comes from the cell above it or from the cell to its
left. How does the number of paths to a cell relate to the numbers of paths to those two?

**Hint 2.** `paths(r, c) = paths(r - 1, c) + paths(r, c - 1)`, and an obstacle has 0 paths, so it
contributes nothing to its neighbors. The start has 1 path (if it's open). Following this
recursion without a memo visits every path one at a time: far too many.

**Hint 3.** Fill a table row by row, left to right, so both cells a cell needs are done. Careful
with the first row: a cell to the right of an obstacle in row 0 has no path at all, because it
can only be reached from the left. The same goes for the first column below an obstacle.

**Hint 4.** Each row reads only the row above, so one array `ways` of length `n` works: for each
cell, `ways[c] = 0` on an obstacle, otherwise `ways[c] += ways[c - 1]` (the old `ways[c]` is the
count from above). Start with `ways[0] = 1`, which also handles a blocked start.
