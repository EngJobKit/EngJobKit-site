**Hint 1.** Treat the grid as a graph: each land cell is a node, joined to the land cells above,
below, left and right of it. An island is then a connected component. How do you count the
components of a graph?

**Hint 2.** Scan the grid cell by cell. The first time you meet a land cell that no earlier search
has reached, you have found a new island: count it, then visit every cell of that island so the
scan never counts any of them again.

**Hint 3.** "Visit every cell of the island" is a flood fill: a depth-first or breadth-first
search from that cell, stepping only onto land. Mark each cell as visited when you first reach
it, with a seen set or by overwriting the `"1"` with `"0"`.

**Hint 4.** Each cell is marked once and checked by at most four neighbours, so the whole scan
is O(m · n). Use an explicit stack or a queue rather than recursion: a single island can be the
whole grid, and recursion that deep runs out of call stack.
