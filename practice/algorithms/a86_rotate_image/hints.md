**Hint 1.** Work out where one cell goes. After a clockwise quarter turn, row `r` becomes column
`n - 1 - r`, and column `c` becomes row `c`. So `(r, c)` moves to `(c, n - 1 - r)`. With a second
matrix you'd be done; what goes wrong if you write straight into `matrix`?

**Hint 2.** Writing a value into its new place overwrites a value that hasn't moved yet. Some
rearrangements avoid that because they only ever *swap* pairs of cells. Which simple flips of a
square are made of swaps?

**Hint 3.** Two flips make a rotation. Flipping over the main diagonal (the transpose) sends
`(r, c)` to `(c, r)`. Mirroring each row left to right then sends `(c, r)` to `(c, n - 1 - r)`.

**Hint 4.** For the transpose, swap `matrix[r][c]` with `matrix[c][r]` only for `c > r`; doing it
for every pair swaps each one twice and undoes it. Then reverse each row with two pointers moving
inwards.
