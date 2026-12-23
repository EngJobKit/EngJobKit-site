**Hint 1.** Comparing position by position fails as soon as one string has an extra letter:
`"stone"` and `"tones"` differ everywhere, yet two edits are enough. Think about the first (or
last) letters of the two strings instead.

**Hint 2.** If the first letters match, keep them: the answer is the distance between the rest.
If not, the first edit can be a replace (both move on), a delete (only `word1` moves on) or an
insert (only `word2` moves on). Try all three: `1 + min(...)`. An empty string against one with
`k` letters costs `k`.

**Hint 3.** Only the two positions `(i, j)` matter, so there are `(m + 1) × (n + 1)` different
questions, but the plain recursion branches three ways on every mismatch. Memoize on `(i, j)`.

**Hint 4.** Bottom-up: `dp[i][j]` for the prefixes `word1[:i]` and `word2[:j]`, with
`dp[i][0] = i` and `dp[0][j] = j`. A cell takes the diagonal when the letters match, else 1 plus
the smallest of the cells above (delete), to the left (insert) and diagonal (replace). Two rows
are enough.
