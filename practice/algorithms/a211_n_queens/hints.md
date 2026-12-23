**Hint 1.** Two queens in one row attack each other, and `n` queens need `n` rows, so a valid
placement has exactly one queen in each row. The task is then to choose a column for row 0, a
column for row 1, and so on.

**Hint 2.** Choose the columns row by row with recursion, and check each new queen against the
queens above it *before* going on to the next row. An attacked square ends that branch at once,
together with every placement that would have continued from it. That's
[backtracking](#/algo/learn/patterns/backtracking).

**Hint 3.** Comparing a square with every queen placed so far is O(n). It can be O(1). Along a
diagonal running down to the right, `row - col` stays the same; along one running down to the
left, `row + col` stays the same. Keep three sets: the columns in use, the `row - col` values in
use and the `row + col` values in use.

**Hint 4.** `place(row)`: if `row == n`, every row has a queen, so record the board. Otherwise, for
each `col` whose column and two diagonals are all free, add them to the sets, remember `col` for
this row, call `place(row + 1)`, then remove them again. Build the strings only when a board is
complete.
