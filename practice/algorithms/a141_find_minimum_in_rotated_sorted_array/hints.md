**Hint 1.** `min(nums)` is O(n). For O(log n) you need a binary search, so you need a yes-or-no
question about an element that reads no, no, ..., no, yes, yes, ..., yes along the array, with
the minimum at the first yes.

**Hint 2.** The array is two sorted runs: the larger values first, then the smaller ones, ending
with `nums[-1]`. How does every value of the first run compare with the last element? And every
value of the second run?

**Hint 3.** Ask "is `nums[i] <= nums[-1]`?" Every first-run value is larger than `nums[-1]` and
every second-run value is at most `nums[-1]`, so the answers flip exactly once, at the minimum.
If the array isn't rotated, every answer is yes and the first one is index 0.

**Hint 4.** Search for the first yes: `lo, hi = 0, len(nums) - 1`; while `lo < hi`, take
`mid = (lo + hi) // 2`. If `nums[mid] <= nums[-1]`, set `hi = mid`, else `lo = mid + 1`. Return
`nums[lo]`.
