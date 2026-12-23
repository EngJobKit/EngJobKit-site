**Hint 1.** For sums, Kadane's algorithm keeps the best sum of a subarray ending at each index.
Try the same with products on `[-2, 3, -4]`: the best product ending at index 1 is 3, but the
answer at index 2 needs `-2 × 3`, which was the *worst* product ending at index 1.

**Hint 2.** Multiplying by a negative number turns the largest product into the smallest and the
smallest into the largest. So keep two values for each end position: the largest and the smallest
product of a subarray ending there.

**Hint 3.** A subarray ending at `x` is either `x` alone or extends the subarray ending just
before it. So the new largest is `max(x, hi × x, lo × x)` and the new smallest is
`min(x, hi × x, lo × x)`, both computed from the old `hi` and `lo`. Starting fresh at `x` is what
lets a 0 reset everything.

**Hint 4.** Keep the best `hi` seen so far as the answer, and start all three at `nums[0]` (not
at 1 or 0, which could beat every real subarray). One pass, O(n) time and O(1) space.
