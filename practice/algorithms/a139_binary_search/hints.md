**Hint 1.** Reading every element finds the target in O(n). To get O(log n), each step has to rule
out half of the elements that are left. Which single element tells you the most?

**Hint 2.** Compare `target` with the middle element. Because `nums` is sorted, if the middle
element is smaller than `target`, so is everything to its left, and the target can only be to its
right.

**Hint 3.** Keep two indices, `lo` and `hi`, with the promise "if `target` is in `nums`, its index
is between `lo` and `hi`". Start with the whole list and shrink the range from one side each step.

**Hint 4.** Loop while `lo <= hi`. Take `mid = (lo + hi) // 2`. If `nums[mid] == target`, return
`mid`; if it's smaller, set `lo = mid + 1`; otherwise set `hi = mid - 1`. When the range is empty,
return `-1`. See [binary search](#/algo/learn/data-structures/binary-search).
