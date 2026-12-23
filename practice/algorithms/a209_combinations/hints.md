**Hint 1.** These are the subsets of `[1, ..., n]` that have exactly `k` elements. How many are
there? C(n, k) = n! / (k! · (n - k)!), which can be far fewer than the 2ⁿ subsets: for `n = 24`
and `k = 22` it is 276, against 16.8 million.

**Hint 2.** Use the search from [Subsets](#/algo/problem/a46_subsets): a `start` number, and
after choosing `x` the next choice comes from `x + 1` on, so each combination is built in
increasing order only. Record the path when it holds `k` numbers, and return without going
deeper.

**Hint 3.** That search still walks into branches that can't finish. With `n = 24` and
`k = 24`, every path that skips a number is doomed, yet it is explored to the end. When the path
still needs `need` more numbers, which values can the next one take and still leave room for
the rest?

**Hint 4.** The next number can be at most `n - need + 1`: after it come `need - 1` more, each
bigger. Loop `for x in range(start, n - need + 2)`. Now every branch the search enters ends in a
combination, and the work is proportional to the answer.
