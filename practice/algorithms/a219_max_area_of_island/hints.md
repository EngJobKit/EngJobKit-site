**Hint 1.** An island is a connected component of land cells, so its area is the number of cells a
search from any one of its cells reaches. Searching from every land cell gives the right answer.
How many times does that measure the same island?

**Hint 2.** Measure each island once. Scan the grid, and start a search only from a land cell that
no earlier search has reached. Mark every cell a search reaches, so later starts skip it.

**Hint 3.** Make the search count as it goes: add one each time a cell is reached (or popped),
and compare the total with the best so far when the island is finished.

**Hint 4.** Every cell is marked once, so the whole thing is O(m · n). Use an explicit stack or a
queue: an island can cover the whole grid, and a recursive search that deep can run out of call
stack.
