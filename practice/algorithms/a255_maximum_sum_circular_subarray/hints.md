**Hint 1.** Without the wrap-around this is the classic maximum subarray, solved by Kadane's
algorithm in one pass. So split the answers into two kinds: runs that don't wrap, and runs that
do. Kadane already handles the first kind.

**Hint 2.** A run that wraps is a suffix of the array followed by a prefix. What is left over
when you remove it from the array? A run in the middle that doesn't wrap.

**Hint 3.** The wrapping run's sum is `total - (sum of the middle run)`. To make it as large as
possible, make the middle run's sum as *small* as possible: Kadane with `min` instead of `max`.
The answer is `max(best_max, total - best_min)`.

**Hint 4.** One trap: if every number is negative, the smallest run is the whole array, and
`total - best_min = 0` describes the empty subarray, which isn't allowed. When `best_max < 0`,
return `best_max`.
