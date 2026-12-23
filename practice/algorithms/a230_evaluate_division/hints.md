**Hint 1.** If you know `a / b` and `b / c`, then `a / c = (a / b) · (b / c)`. And if you know
`a / b`, you also know `b / a`. What structure links the variables so that you can chain facts
like this?

**Hint 2.** Make a graph: one node per variable, and for each fact `a / b = v`, an edge `a → b`
with weight `v` and an edge `b → a` with weight `1 / v`. The answer to `c / d` is the product of
the weights along any path from `c` to `d`.

**Hint 3.** Because the facts are consistent, *every* path from `c` to `d` gives the same product,
so you only need to find one. A BFS or DFS from `c` with a visited set does it in linear time,
carrying the product so far. Exploring every path instead (unmarking nodes as you back out) is
exponential on graphs with many cycles.

**Hint 4.** Before searching, return `-1.0` if `c` or `d` never appears in an equation (this covers
`w / w` in Example 1). If the search ends without reaching `d`, the two are in different groups:
also `-1.0`.
