**Hint 1.** Write the neighbour count first: for cell `(r, c)`, add up the cells in rows `r - 1`
to `r + 1` and columns `c - 1` to `c + 1` that are on the board, then subtract the cell itself.
Then try updating the board cell by cell as you go. Why does Example 1 come out wrong?

**Hint 2.** A cell updated early is read again later as someone's neighbour, and by then it
shows the new generation. A copy of the board fixes that with O(m · n) extra space. Can each cell
remember its old state *and* its new one?

**Hint 3.** The states are only 0 and 1, which use one bit. Keep the current state in bit 0 and
write the next state into bit 1. Counting with `board[r][c] & 1` reads only the current state,
whatever bit 1 holds.

**Hint 4.** In a first pass, set bit 1 (`board[r][c] |= 2`) for every cell that is live in the
next generation. In a second pass, shift every cell right by one (`board[r][c] >>= 1`), so bit 1
becomes the state.
