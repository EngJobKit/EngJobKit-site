**Hint 1.** A search from each `1` to the nearest `0` is correct, but on a large matrix with few
0s, every search covers a big part of the matrix. Which side has fewer, more useful starting
points: the 1s or the 0s?

**Hint 2.** Turn it round and search from the 0s. Put **every** 0 into a queue at distance 0, then
run one breadth-first search from all of them together.

**Hint 3.** A breadth-first search hands out cells in order of distance, so the first time it
reaches a cell is along a shortest path from some 0. Record that distance at once and never
change it; a distance grid initialised to -1 also tells you which cells are unreached.

**Hint 4.** Another O(m · n) way, with no queue: dynamic programming in two passes. Going from the
top-left to the bottom-right, set each 1 to `1 + min(up, left)`. Then, going from the bottom-right
back to the top-left, lower it to `1 + min(down, right)` where that is smaller. Between them, the
two passes follow a shortest path to the nearest 0 whichever direction it lies in.
