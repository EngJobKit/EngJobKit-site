**Hint 1.** Every step costs the same, so "the fewest steps" is a shortest path in an unweighted
graph whose nodes are the empty cells. Which search finds those? Why does a depth-first search
not do it?

**Hint 2.** Breadth-first search from the entrance reaches cells in order of distance: every cell
one step away, then every cell two steps away, and so on. So the first exit it reaches is a
nearest one, and you can stop right there.

**Hint 3.** Count the steps by processing the search one level at a time (or store each cell's
distance when you queue it). Mark a cell as seen when you queue it, not when you take it out, so
no cell is queued twice.

**Hint 4.** Mark the entrance as seen before you start. Then the search never "discovers" it, so
it can't be mistaken for an exit even when it is on the border. Check for an exit when you
discover a cell: an empty cell with `r == 0`, `r == m - 1`, `c == 0` or `c == n - 1`.
