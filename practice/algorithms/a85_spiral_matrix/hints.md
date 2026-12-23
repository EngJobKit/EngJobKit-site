**Hint 1.** Trace Example 1 by hand and note what you visit after each straight run. Every run
removes a whole row or column from what is left. What shape do the unvisited cells always form?

**Hint 2.** The unvisited cells are always a rectangle. Describe it with four numbers: `top`,
`bottom`, `left` and `right`, the first and last row and column still to visit.

**Hint 3.** One loop round the ring: walk the top row and then do `top += 1`; walk the right
column and do `right -= 1`; walk the bottom row backwards and do `bottom -= 1`; walk the left
column upwards and do `left += 1`. Repeat while `top <= bottom` and `left <= right`.

**Hint 4.** Try Example 1, where the last ring is a single row. After its top row is walked,
`top > bottom`, but the loop round the ring hasn't finished, and walking "the bottom row" would
visit the same cells again. Check `top <= bottom` before the bottom row and `left <= right`
before the left column.
