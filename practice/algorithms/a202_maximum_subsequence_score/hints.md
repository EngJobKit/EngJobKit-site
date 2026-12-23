**Hint 1.** The score mixes two things: a sum, which wants many large `nums1` values, and a
minimum, which a single small `nums2` value ruins. Try fixing one of them. If you knew which index
supplies the minimum `nums2` value, what would you choose for the other `k - 1`?

**Hint 2.** With index `i` as the minimum, every other chosen index needs `nums2[j] >= nums2[i]`,
and among those you'd take the `k - 1` largest `nums1` values. Doing that from scratch for every
`i` is O(n² log n).

**Hint 3.** Sort the indices by `nums2` from largest to smallest. Walking down that order, the
current `nums2` value is the smallest seen so far, and the set of allowed indices only grows: you
need the `k` largest `nums1` values of a growing set.

**Hint 4.** Keep those `k` values in a min-heap with a running sum. Push each new `nums1` value,
pop the smallest when the heap exceeds `k`, and whenever the heap holds exactly `k` values, try
`sum * current nums2`. (Use 64-bit integers in Java and C++.)
