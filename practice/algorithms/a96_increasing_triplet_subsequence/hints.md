**Hint 1.** Try each index `j` as the middle of the triple. It works when some value to its left is
smaller and some value to its right is larger, that is, when the smallest value before `j` is below
`nums[j]` and the largest value after `j` is above it.

**Hint 2.** Precompute both with two passes: `left_min[j]`, the smallest value before `j`, and
`right_max[j]`, the largest value after `j`. That's O(n) time and O(n) space. Now drop the arrays.

**Hint 3.** Scan once, keeping two numbers: `first`, the smallest value seen so far, and `second`,
the smallest value seen so far that has something smaller before it. Any value larger than
`second` completes a triple.

**Hint 4.** For each `x`: if `x <= first`, set `first = x`; otherwise if `x <= second`, set
`second = x`; otherwise return `True`. Use `<=` so equal values never count as increasing. A later
`first` may sit after `second`, and that's fine: `second` still means "some smaller value came
before me".
