**Hint 1.** A plain binary search finds *some* copy of `target`, not necessarily the first or the
last. Walking outward from it to the ends of the run is O(n) when the whole array is the target
(Example 3).

**Hint 2.** Split the question in two. The first occurrence is the first index with
`nums[i] >= target`. The last occurrence is one before the first index with `nums[i] > target`.
Each is a "first yes" boundary, and each is one binary search.

**Hint 3.** Write one helper, `first_at_least(x)`: the first index whose value is at least `x`, or
`len(nums)` if there is none. Use a half-open range, `lo, hi = 0, len(nums)`, so that "none" comes
back as `len(nums)`.

**Hint 4.** `first = first_at_least(target)`. If `first == len(nums)` or `nums[first] != target`,
return `[-1, -1]`. Otherwise the values are integers, so the first value above `target` is the
first at least `target + 1`: `last = first_at_least(target + 1) - 1`.
