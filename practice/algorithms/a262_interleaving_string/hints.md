**Hint 1.** If the lengths don't add up, the answer is `False` straight away. Otherwise, walk
through `s3` one letter at a time. Each letter must be the next unused letter of `s1` or of `s2`.
When both match, which one do you take? Example 2 shows that guessing can be wrong.

**Hint 2.** Try both. With `i` letters of `s1` and `j` letters of `s2` used, the next letter of
`s3` is `s3[i + j]`, so `can(i, j)` is true if `s1[i] == s3[i + j]` and `can(i + 1, j)`, or
`s2[j] == s3[i + j]` and `can(i, j + 1)`. Both strings used up means success.

**Hint 3.** The position in `s3` is always `i + j`, so the pair `(i, j)` is the whole state: at
most 101 × 101 of them. The plain recursion can explore an exponential number of paths through
them (try `s1 = s2 = "aaa…a"` with a `b` at the end of `s3`). Memoize on `(i, j)`.

**Hint 4.** As a table: `dp[i][j]` says whether `s1[:i]` and `s2[:j]` interleave into
`s3[:i + j]`. An interleaving is a path from the top-left corner that steps down (a letter of
`s1`) or right (a letter of `s2`). Each row needs only the row above it, so one row of
`len(s2) + 1` booleans is enough.
