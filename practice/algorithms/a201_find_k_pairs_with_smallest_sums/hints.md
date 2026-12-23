**Hint 1.** There can be 10^10 pairs, so listing them all is out. But `k` is at most 10^4: aim for
work that depends on `k`, not on the number of pairs.

**Hint 2.** Picture a grid with `nums1` down the side and `nums2` across the top, each cell holding
`nums1[i] + nums2[j]`. Because both arrays are sorted, every row increases to the right and every
column increases downward.

**Hint 3.** Each row is a sorted list. Finding the `k` smallest cells is merging those sorted lists
and stopping after `k` values, like merging k sorted lists with a min-heap.

**Hint 4.** Start the heap with the first cell of each of the first `min(k, len(nums1))` rows, as
`(sum, i, j)`. Pop the smallest, record `[nums1[i], nums2[j]]`, and push the next cell of the same
row, `(i, j + 1)`. Stop after `k` pops: O(k log k).
