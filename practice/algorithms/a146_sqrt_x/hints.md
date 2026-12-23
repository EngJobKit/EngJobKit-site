**Hint 1.** Trying `r = 0, 1, 2, ...` until `r * r` passes `x` works, but `x` can be about two
billion, which takes over 46,000 steps. Can you rule out half of the candidates at a time?

**Hint 2.** "Is `r * r <= x`?" reads yes, yes, ..., yes, no, no, ... as `r` grows, and the answer
is the **last** yes. That's a [binary search on the
answer](#/algo/learn/patterns/binary-search-on-the-answer): search over `r`, not over an array.

**Hint 3.** The answer is between 0 and `x`. Keep it inside `[lo, hi]`. If `mid * mid <= x`, `mid`
could be the answer, so keep it: `lo = mid`. Otherwise everything from `mid` up is too big:
`hi = mid - 1`.

**Hint 4.** With `lo = mid`, round `mid` **up**: `mid = (lo + hi + 1) // 2`. Rounding down would
pick `mid = lo` when `hi = lo + 1`, and `lo = mid` would change nothing, forever. Loop while
`lo < hi` and return `lo`. In Java or C++, keep `lo`, `hi` and `mid` in 64-bit integers: both
`mid * mid` and `lo + hi + 1` can overflow an int.
