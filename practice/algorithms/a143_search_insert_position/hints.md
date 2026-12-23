**Hint 1.** Found or not, the answer is the same thing: the number of values in `nums` that are
smaller than `target`. Check it on all three examples.

**Hint 2.** Because `nums` is sorted, the values smaller than `target` form a prefix. So you are
looking for the first index `i` with `nums[i] >= target`, or `len(nums)` if there is none. The
answers to "is `nums[i] >= target`?" read no, no, ..., yes, yes.

**Hint 3.** Binary search for the first yes. The answer can be `len(nums)`, so let the range run
one past the last index: `lo, hi = 0, len(nums)`.

**Hint 4.** While `lo < hi`, take `mid = (lo + hi) // 2`. If `nums[mid] >= target`, the answer is
`mid` or to its left: `hi = mid`. Otherwise it is to the right: `lo = mid + 1`. Return `lo`.
