**Hint 1.** Merging the arrays and reading the middle is O(m + n). The median only needs the
values split into a lower half and an upper half of the right sizes. Think about where that split
falls in each array.

**Hint 2.** Say the lower half takes the first `i` values of `nums1`. The lower half must hold
`half = (m + n + 1) // 2` values, so it takes the first `j = half - i` values of `nums2`. The
whole split is decided by one number, `i`.

**Hint 3.** The split is right when nothing on the left is bigger than anything on the right.
Each array is sorted, so only two comparisons matter: `nums1[i - 1] <= nums2[j]` and
`nums2[j - 1] <= nums1[i]`. If `nums2[j - 1] > nums1[i]`, `i` is too small, and so is every
smaller `i`. Binary search for the smallest `i` that isn't too small.

**Hint 4.** Search `i` over `0..m` in the shorter array, so `j` never leaves `0..n`. Then the lower
half's largest value is `max(nums1[i - 1], nums2[j - 1])` and the upper half's smallest is
`min(nums1[i], nums2[j])`, treating a missing value as minus or plus infinity. An odd total's
median is the first; an even total's is their average.
