**Hint 1.** Trying every start and end, with a running sum as the end moves right, is O(n²).
Instead of asking about every subarray, ask a narrower question for each index `i`: what is the
best sum of a subarray that **ends** at `i`?

**Hint 2.** A subarray ending at `i` is either `nums[i]` alone, or a subarray ending at `i - 1`
with `nums[i]` added. So the best one ending at `i` comes straight from the best one ending at
`i - 1`.

**Hint 3.** If the best sum ending at `i - 1` is negative, it can only drag `nums[i]` down: start
a fresh subarray at `i`. If it's positive, extend it. Either way you need one number from the
previous step, not a table.

**Hint 4.** Keep `cur` (the best sum ending here) and `best` (the best anywhere):
`cur = max(x, cur + x)` and `best = max(best, cur)`. Start both at `nums[0]`, not 0, so an
all-negative array returns its largest element.
