**Hint 1.** Sorting by distance to `x` works in O(n log n), but it ignores that `arr` is already
sorted. In a sorted array, what shape do the `k` closest elements form?

**Hint 2.** They form a contiguous block, a window of length `k`. Starting from the whole array,
you could drop whichever end is farther from `x` until `k` elements remain: O(n - k). Can you find
the window's left edge directly?

**Hint 3.** The window starts somewhere in `0 .. n - k`. Compare a window starting at `i` with the
one starting at `i + 1`: they differ only in `arr[i]` (in the first) and `arr[i + k]` (in the
second). If `arr[i + k]` is strictly closer, the answer starts after `i`; otherwise it starts at
`i` or before. That's a yes-or-no question you can
[binary search](#/algo/learn/patterns/binary-search).

**Hint 4.** Compare signed differences, `x - arr[mid] > arr[mid + k] - x`, not absolute values.
With duplicates, absolute values can be equal while the better window is still to the right. With
`lo = 0, hi = n - k`: if the test holds, `lo = mid + 1`, else `hi = mid`. Return
`arr[lo : lo + k]`.
