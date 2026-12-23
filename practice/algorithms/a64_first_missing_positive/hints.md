**Hint 1.** With a hash set of the values, you can try 1, 2, 3, ... in O(n) time, but that uses
O(n) extra space. How large can the answer be, for an array of `n` numbers?

**Hint 2.** `n` numbers can cover at most the values 1 to `n`, so the answer is between 1 and
`n + 1`. Zeros, negatives and anything above `n` can't change it.

**Hint 3.** You only need to know which of 1 to `n` are present, and the array has exactly `n`
slots. Can the array itself record "value `v` is present", say at index `v - 1`?

**Hint 4.** For each index, while `nums[i]` is in 1 to `n` and its home `nums[nums[i] - 1]` doesn't
already hold it, swap it home. Then the first index `i` with `nums[i] != i + 1` gives the answer
`i + 1`, or `n + 1` if there's none. Watch out for duplicates (they'd swap forever) and, in
Python, for the order of a tuple swap.
