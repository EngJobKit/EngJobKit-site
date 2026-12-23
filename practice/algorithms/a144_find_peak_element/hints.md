**Hint 1.** Does a peak always exist? Walk from the left: you start above minus infinity, and
you must end above minus infinity too. Somewhere the values have to stop rising. A scan finds
that spot in O(n); you need O(log n), so each step must rule out half of the array.

**Hint 2.** The array isn't sorted, but one comparison still tells you a direction. Compare
`nums[mid]` with `nums[mid + 1]`. If the next value is bigger, you're on an uphill slope. Is
there certainly a peak to the right?

**Hint 3.** Yes: keep walking right from `mid + 1` and the values either keep rising until the end
(the last element is a peak) or drop somewhere (the element before the drop is a peak). If
instead `nums[mid] > nums[mid + 1]`, the same argument walking left says there is a peak at
`mid` or to its left.

**Hint 4.** `lo, hi = 0, len(nums) - 1`. While `lo < hi`: `mid = (lo + hi) // 2`; if
`nums[mid] < nums[mid + 1]`, set `lo = mid + 1`, else `hi = mid`. Return `lo`. Since `mid < hi`,
`mid + 1` is always a valid index.
