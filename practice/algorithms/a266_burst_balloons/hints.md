**Hint 1.** Greedy rules fail. "Smallest balloon first" earns 66 on `[4, 1, 6, 2]`, not 84. And
trying all `n!` orders is hopeless for 300 balloons, so look for subproblems.

**Hint 2.** Splitting on the balloon you burst *first* doesn't give independent halves: once it's
gone, its two neighbors touch, so the left part and the right part interact. Think about the
balloon you burst *last* instead.

**Hint 3.** Pad the row with a 1 at each end. If balloon `k` is the last to go between positions
`left` and `right` (both kept), it stays as a wall while the others burst, so the two sides are
separate problems. When it finally goes, its neighbors are `left` and `right`:
`best(left, right) = max(best(left, k) + best(k, right) + vals[left] * vals[k] * vals[right])`
over `left < k < right`, and 0 when nothing lies between them.

**Hint 4.** There are O(n²) pairs `(left, right)` and each tries O(n) values of `k`. Memoize, or
fill a table by the gap `right - left`, shortest first, so both halves are ready when you need
them: O(n³) time and O(n²) space.
