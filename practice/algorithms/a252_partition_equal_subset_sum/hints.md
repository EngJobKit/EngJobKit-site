**Hint 1.** If the total is odd, the answer is `False` at once. If it's even, a split exists
exactly when some subset adds up to `total / 2`: the remaining elements then make the other half.

**Hint 2.** Trying every subset is 2^n. But what does a partial choice need to remember? Not
which numbers were picked, only how much they add up to. With sums at most `total / 2 <= 10,000`,
there aren't many different states.

**Hint 3.** Keep the set of sums reachable with the numbers seen so far, starting from `{0}`.
Each new number `x` adds `s + x` for every reachable `s`. As a table: `reachable[s]` is `True`
when some subset of the numbers so far adds up to exactly `s`.

**Hint 4.** Update one boolean array in place, looping `s` from `target` down to `x`:
`reachable[s] = reachable[s] or reachable[s - x]`. Going downwards makes sure each number is used
at most once. That's O(n × target) time and O(target) space.
