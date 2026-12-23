**Hint 1.** Think about the robot's last move into a cell. It arrived either from the cell above
or from the cell to the left. How do the routes to those two cells relate to the routes to this
one?

**Hint 2.** `paths(r, c) = paths(r - 1, c) + paths(r, c - 1)`, and every cell in the top row or
the left column has exactly one route (a straight line). The plain recursion is correct, but it
makes about as many calls as there are routes: hundreds of millions for a 17 × 17 grid.

**Hint 3.** The answer for a cell depends only on its row and column, so there are just `m × n`
different questions. Memoize on `(r, c)`, or fill a table row by row from the top-left corner.

**Hint 4.** Each row needs only the row above it, and a cell's new value is "the value above plus
the value to the left". One list updated in place, `row[c] += row[c - 1]`, does it in O(m × n)
time and O(n) space. There is also a closed form: choose which `m - 1` of the `m + n - 2` moves go
down.
