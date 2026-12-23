**Hint 1.** A square with sides parallel to the axes is fixed by two opposite corners. If the query
is `(x, y)` and `(px, py)` is the corner across the diagonal, with `|px - x| == |py - y| > 0`, the
other two corners must be `(x, py)` and `(px, y)`. How quickly can you count the copies of those?

**Hint 2.** Keep a [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from each point to
its number of copies. Trying every distinct stored point as the diagonal corner is then one pass,
and each diagonal adds the product of the three corners' copies.

**Hint 3.** You can look at fewer points. Every square with a corner at `(x, y)` also has a corner
straight above or below it, `(x, py)`, in the query's own column, and that corner alone fixes the
side `d = py - y`. Keep, for each `x`, the `y` values of the points in that column.

**Hint 4.** For each `py` in the query's column other than `y`, add
`copies(x, py) * copies(x + d, y) * copies(x + d, py)` for the square on one side, and the same
with `x - d` for the square on the other side.
