**Hint 1.** For one `"O"`, you can decide by searching its region and checking whether the search
reaches the border. Doing that from every `"O"` is correct. How much work is it when one enclosed
region has thousands of cells?

**Hint 2.** Turn the question round. Which cells survive? Exactly those connected to an `"O"` on
the border. So start from the border instead of from each cell.

**Hint 3.** Put every border `"O"` on a stack and run one search from all of them together,
marking each `"O"` it reaches as safe (overwrite it with a third symbol such as `"S"`). The
search steps only onto unmarked `"O"` cells.

**Hint 4.** Then sweep the board once: an `"O"` that is still unmarked was never reached, so it
is surrounded and becomes `"X"`; every `"S"` goes back to `"O"`. Each cell is handled a constant
number of times: O(m · n). Use an explicit stack, since a region can wind through the whole board.
