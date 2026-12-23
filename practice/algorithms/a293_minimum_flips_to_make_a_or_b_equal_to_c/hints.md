**Hint 1.** OR works on each bit column separately, and a flip changes one column only. Does
fixing one column ever affect another?

**Hint 2.** Then the total is the sum of the cheapest fix for each column. A column has only
eight possible combinations of a bit of `a`, a bit of `b` and a bit of `c`. Write down the cost of
each.

**Hint 3.** If the bit of `c` is 1, you need at least one 1: 0 flips if `a` or `b` already has
it, else 1. If the bit of `c` is 0, both bits must be 0: one flip for every 1 among them, so 0, 1
or 2.

**Hint 4.** Read the lowest bits with `& 1`, add the column's cost, and shift all three numbers
right. Keep going while any of them is non-zero: `a` or `b` can have 1s above the highest 1 of
`c`, and those must be cleared too.
