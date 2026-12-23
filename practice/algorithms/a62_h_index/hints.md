**Hint 1.** Check the definition on a small example by hand. Which papers would you look at first
to decide whether `h = 3` works?

**Hint 2.** Sort the citations in decreasing order. `h` works when the `h`-th largest count is at
least `h`. The answer is the largest such `h`, which gives an O(n log n) solution.

**Hint 3.** For O(n), notice that the answer is at most `n`. A paper cited 10^9 times helps
exactly as much as one cited `n` times, so every count can be capped at `n`. Values between 0 and
`n` can be counted into an array instead of sorted.

**Hint 4.** Let `buckets[c]` be the number of papers with exactly `c` citations (with `c = n`
meaning `n` or more). Walk `h` from `n` down to 0, adding `buckets[h]` to a running total of
papers with at least `h` citations. The first `h` where the total reaches `h` is the answer.
