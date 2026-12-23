**Hint 1.** Work out `n = 1, 2, 3` by hand (1, 2 and 5 tilings). In the `n = 3` board, two of
the five tilings use a pair of trominoes. What does the left edge of the uncovered part look like
while you build such a tiling from left to right?

**Hint 2.** Building from the left, the uncovered part always starts with a straight edge or with
a single cell sticking out of it (top or bottom). So use two counts: `full[k]`, the ways to cover
exactly the first `k` columns, and `part[k]`, the ways to cover the first `k` columns plus the top
cell of column `k`. The bottom version is the mirror image, with the same count.

**Hint 3.** Look at the tile that covers the last cell. `full[k] = full[k - 1] + full[k - 2] +
2 × part[k - 2]`: an upright domino, two flat dominoes, or a tromino fitting a notch (top or
bottom). And `part[k] = full[k - 1] + part[k - 1]`: a tromino, or a flat domino on top.

**Hint 4.** Start from `full[0] = full[1] = 1` and `part[0] = 0`, and take everything modulo
`10^9 + 7` as you go. (The two counts can also be folded into one recurrence,
`full[n] = 2 × full[n - 1] + full[n - 3]`.) O(n) time.
