## Understand the problem

"Remove" here doesn't mean making the array shorter. It means gathering the elements that aren't
`val` at the front of the array, in the first `k` slots, and returning `k`. Whatever is left in
slots `k` and beyond is ignored, and so is the order of the kept elements.

| `nums`, `val` | `k` | A valid `nums` afterwards |
|---|---|---|
| `[4, 1, 4, 2, 4]`, 4 | 2 | `[1, 2, _, _, _]` or `[2, 1, _, _, _]` |
| `[0, 3, 3, 7, 1, 3, 9]`, 3 | 4 | `[0, 7, 1, 9, _, _, _]` |
| `[5, 6]`, 8 | 2 | `[5, 6]`: `val` isn't there |
| `[2, 2, 2]`, 2 | 0 | anything |
| `[]`, 1 | 0 | `[]` |

Ask about the edge cases: an empty array, `val` absent, every element equal to `val`, and copies
of `val` at the very start or end.

## Brute force: delete each copy

The direct approach deletes each occurrence:

```python
while val in nums:
    nums.remove(val)
return len(nums)
```

It's correct, but each `remove()` scans from the front to find a copy, then shifts every element
after it one slot left. With n elements and up to n copies, that's **O(n²) time**. The worst case
puts the copies of `val` at the back: every call scans the whole front half and then shifts the
whole back half. For 40,000 elements that's hundreds of millions of steps. (Both loops hide inside
built-ins: see [Python operations that hide a loop](#/algo/learn/complexity/python-operations-that-hide-a-loop).)

The waste is in the shifting: an element that's kept can move many times, one slot per deletion
to its left.

## The key insight: move each kept element once

A kept element's final slot is simply "the number of kept elements before it". So walk the array
once, counting kept elements in `write`, and copy each kept element straight to `nums[write]`.
These are [read and write pointers](#/algo/learn/patterns/same-direction-and-one-per-sequence):
both move left to right, `read` on every step and `write` only when an element is kept.

`nums = [0, 3, 3, 7, 1, 3, 9]`, `val = 3`:

```array
label: nums
values: 0 3 3 7 1 3 9
pointers: write=0 read=0
caption: 0 is kept: copy it to nums[0] (onto itself), write = 1
---
label: nums
values: 0 3 3 7 1 3 9
pointers: write=1 read=1
highlight: 0
caption: 3 and the next 3 are skipped: read moves on, write stays at 1
---
label: nums
values: 0 7 3 7 1 3 9
pointers: write=1 read=3
highlight: 0 1
caption: 7 is kept: copy it to nums[1], write = 2
---
label: nums
values: 0 7 1 7 1 3 9
pointers: write=2 read=4
highlight: 0..2
caption: 1 is kept: copy it to nums[2], write = 3
---
label: nums
values: 0 7 1 9 1 3 9
pointers: write=3 read=6
highlight: 0..3
caption: 3 skipped, 9 kept: copied to nums[3]. k = write = 4
```

The slots after index 3 still hold old values (`1, 3, 9`), and that's allowed.

## The solution

```solution
```

**Why it never loses data.** `write` counts the kept elements among those read so far, so
`write <= read` at every step. Writing to `nums[write]` overwrites either the element being read
(when they're equal) or an element that was already read: a copy of `val`, or a kept element
that has already been copied further left. No element is overwritten before it's read.

**Why the front is right.** After the loop, `nums[0..write-1]` holds every kept element, each
copied once, in its original order. The order is a bonus here: the problem allows any order.

## Complexity

- **Time: O(n).** One pass, with at most one copy per element.
- **Space: O(1).** Two indices.

Building a new list, `nums[:] = [x for x in nums if x != val]`, is also O(n) time and passes the
tests, but it uses O(n) extra memory for the new list, which the problem rules out.

## Pitfalls and variations

- **Removing inside a `for` loop over the same list** skips elements. In
  `for x in nums: if x == val: nums.remove(x)`, the next element slides into the current index
  and the loop moves past it: with `[3, 3, 1]` and `val = 3`, the second 3 survives. Looping over
  `range(len(nums))` and deleting runs off the end of the shrinking list instead.
- **Returning the wrong count**, such as the number of removed elements instead of kept ones.
- **When copies of `val` are rare**, the read/write pass still copies almost every element. A
  second version swaps instead: when `nums[i] == val`, overwrite it with the last element and
  shrink the array's logical length by one, without advancing `i` (the moved element hasn't been
  checked yet). It writes once per removed element instead of once per kept one, but it doesn't
  keep the original order.
- **[Remove Duplicates from Sorted Array](#/algo/problem/a58_remove_duplicates_from_sorted_array)**
  uses the same two pointers with a different test: keep an element if it differs from the last
  one kept. **Move Zeroes** is this problem with `val = 0`, plus filling the tail with zeros
  afterwards.
