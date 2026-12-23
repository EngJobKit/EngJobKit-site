**Hint 1.** You could simulate it: each minute, scan the whole grid and rot every fresh orange
that has a rotten neighbour. That is correct. How many minutes can it take, and what does each
minute cost, when the oranges form one long winding line?

**Hint 2.** The minute an orange rots is its distance, in steps through oranges, from the
*nearest* rotten orange at the start. Distances in a grid where every step costs the same are what
breadth-first search computes.

**Hint 3.** Start the search from all the rotten oranges at once: put them all in the first wave.
Each wave is one minute; the next wave is the fresh oranges next to the current one. Rot an
orange (set it to 2) when you add it to a wave, so no orange joins twice.

**Hint 4.** Count the fresh oranges at the start and subtract one each time an orange rots. When
the waves run out, the answer is the number of waves that rotted something, or `-1` if the count
isn't zero. Watch the case with no fresh oranges at all: the answer is 0, not 1.
