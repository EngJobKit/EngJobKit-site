**Hint 1.** "Try every coin as the next one" counts `1 + 2` and `2 + 1` separately: that counts
ordered sequences, not combinations. To count each combination once, build every combination in
one fixed order, for example all the coins of the first value, then all of the second, and so on.

**Hint 2.** So the state needs the coins you may still use. With `ways(i, left)` the number of
combinations of `coins[i:]` that make `left`: either use `coins[i]` once more and stay at `i`, or
move on to `i + 1` for good. `ways(i, 0) = 1`, and running out of coins with money left is 0.

**Hint 3.** There are only `len(coins) × (amount + 1)` pairs `(i, left)`, but the plain recursion
visits them over and over: at least once per combination, and the answer can be two billion.
Memoize on the pair.

**Hint 4.** Bottom-up, one array is enough: `dp = [1, 0, 0, ...]`, then for each coin `c` (the
**outer** loop), for `a` from `c` up to `amount`, `dp[a] += dp[a - c]`. Swapping the loops counts
sequences instead.
