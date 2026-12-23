**Hint 1.** Work from the front of both strings. Without stars it's easy: the first characters
must match (a `.` matches anything), then the rest of the string must match the rest of the
pattern. A star changes things only when the *next* pattern character is `*`, so look one ahead.

**Hint 2.** When `p[j + 1] == '*'`, the element `p[j]` can be used zero times (skip `p[j]` and the
star: move to `j + 2`) or once more (if `p[j]` matches `s[i]`, move to `i + 1` and stay at `j`,
so the star can take more). Either choice may be the right one, so try both.

**Hint 3.** That recursion is exponential: with 30 `a`s against ten `a*` and then a `b`, it
tries all 211 million ways of sharing the `a`s among the stars before answering false. But each
call depends only on where it is in each string, `(i, j)`, so there are only
`(len(s) + 1) × (len(p) + 1)` different questions. Memoize on `(i, j)`.

**Hint 4.** Bottom-up: `dp[i][j]` is whether `s[i:]` matches `p[j:]`. `dp[len(s)][len(p)]` is true
(both empty), and the rest fills from the bottom-right corner. Note that `i == len(s)` is still a
valid row: an empty rest of the string can match a pattern like `x*y*`.
