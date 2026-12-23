**Hint 1.** Trying all `2^n` sign choices is a short recursion: for each number, add it or
subtract it, and count the leaves whose total is `target`. With 30 numbers that's over a billion
leaves. What repeats?

**Hint 2.** After deciding the first `i` signs, all that matters for the rest is `i` and the
running total. Different sign choices reach the same total (with `[1, 1, 2]`, both `+1 - 1` and
`-1 + 1` arrive at the 2 with a total of 0), and the total always lies between `-sum(nums)` and
`sum(nums)`. Memoize on `(i, total)`.

**Hint 3.** There's a neater view. Call `P` the sum of the numbers that get `+` and `N` the sum of
the others. Then `P - N = target` and `P + N = sum(nums)`, so `P = (sum(nums) + target) / 2`. If
that isn't a whole number between 0 and `sum(nums)`, the answer is 0.

**Hint 4.** Now count the subsets of `nums` that add up to `P`: a 0/1 knapsack. `dp = [1, 0, ...]`
of size `P + 1`, and for each number `x`, for `a` from `P` **down** to `x`, `dp[a] += dp[a - x]`.
Going down makes each number count at most once, and a 0 doubles every count, as it should.
