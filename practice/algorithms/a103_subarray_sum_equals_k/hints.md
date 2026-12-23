**Hint 1.** Trying every start and extending a running sum to every end is O(n²). A sliding window
doesn't work here: with negative numbers, growing a window can lower its sum, so there's no rule
for when to shrink it.

**Hint 2.** Let `prefix[i]` be the sum of the first `i` elements. Then the subarray `nums[j:i]`
sums to `prefix[i] - prefix[j]`. Rewrite "this subarray sums to `k`" in terms of two prefix sums.

**Hint 3.** For a subarray ending at the current position to sum to `k`, an earlier prefix sum
must equal `total - k`, where `total` is the running sum so far. The number of such subarrays is
the number of earlier prefixes with exactly that sum.

**Hint 4.** Walk once, keeping a hash map from prefix sum to how many times it has occurred,
seeded with `{0: 1}` for the empty prefix. At each element: add `nums[i]` to `total`, add
`seen[total - k]` to the answer, **then** record `total`.
