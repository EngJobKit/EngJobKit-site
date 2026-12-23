**Hint 1.** The altitude at checkpoint `k` is the sum of the first `k` gains. Write out the
altitudes for Example 1 by hand: 0, 3, 2, 6, 0, 2.

**Hint 2.** Computing each altitude with `sum(gain[:k])` repeats almost all of the previous sum
every time: O(n²) in total. How does the altitude at checkpoint `k + 1` relate to the one at `k`?

**Hint 3.** It is the previous altitude plus `gain[k]`. Keep a running altitude, add each gain to
it, and remember the largest value it reaches.

**Hint 4.** Start both the altitude and the best-so-far at 0, because the starting checkpoint
counts. Then a trail that only goes down correctly returns 0.
