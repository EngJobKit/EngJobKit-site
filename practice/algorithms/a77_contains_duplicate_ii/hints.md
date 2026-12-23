**Hint 1.** The brute force checks, for every index, the next `k` indices for an equal value:
O(n · k). When you reach index `j`, which earlier copy of `nums[j]` is the only one worth
checking?

**Hint 2.** The closest earlier copy is the most recent one. A dict from value to the last index
where it appeared answers "how far back was the previous copy?" in O(1).

**Hint 3.** Or keep only what can still matter: the values at the last `k` indices. If `nums[j]`
is among them, return `True`. A set of those values works, as long as you remove the value that
falls out of range at each step.

**Hint 4.** Walk the array with a set `window`. At index `i`, if `nums[i]` is in `window`, return
`True`; then add it, and if `i >= k`, remove `nums[i - k]`. This is a
[sliding window](#/algo/learn/patterns/sliding-window) of size `k`.
