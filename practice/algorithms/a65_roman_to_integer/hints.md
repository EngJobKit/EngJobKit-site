**Hint 1.** Start with a numeral that has no subtractive pairs, such as `"MDCLXVI"`: the answer is
just the sum of its symbols. A dict from symbol to value makes each lookup O(1).

**Hint 2.** In normal order the values never increase from left to right. Where in a valid numeral
is a symbol smaller than the symbol right after it?

**Hint 3.** Only in the six pairs. So you don't need a table of pairs: look at each symbol and its
right neighbour. If the neighbour is larger, this symbol is subtracted; otherwise it is added. In
`"IX"`, I is smaller than X, so the total is -1 + 10 = 9.

**Hint 4.** One pass with `total = 0`. For each index `i`, let `v` be the value of `s[i]`. If
`i + 1 < len(s)` and `v` is less than the value of `s[i + 1]`, subtract `v`; otherwise add it. The
last symbol is always added.
