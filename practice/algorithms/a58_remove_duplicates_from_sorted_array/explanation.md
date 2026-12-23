## Understand the problem

Keep one copy of each value, gathered at the front of the array in their original (increasing)
order, and return how many there are. Slots after the first `k` are ignored.

| `nums` | `k` | First `k` elements afterwards |
|---|---|---|
| `[3, 3, 5]` | 2 | `[3, 5]` |
| `[-2, -2, 0, 1, 1, 1, 4, 4]` | 4 | `[-2, 0, 1, 4]` |
| `[2, 4, 8]` | 3 | `[2, 4, 8]`: no duplicates |
| `[7, 7, 7, 7]` | 1 | `[7]` |
| `[5]` | 1 | `[5]` |

The word that matters is **sorted**: every copy of a value is next to the others, so "is this a
duplicate?" only needs a look at the previous value, not a set of everything seen. Unlike
[Remove Element](#/algo/problem/a57_remove_element), the order of the kept values is checked.

## Brute force

Two natural first attempts:

- **Delete each duplicate** as you find it. `del nums[i]` shifts every later element one slot
  left, so with many duplicates this is **O(n²)**. In Python the shifting runs in C and is fast
  enough for these tests, but in an interview it's the answer to improve on.
- **Use a set**: `unique = sorted(set(nums))`, then copy it into the front. That's O(n log n) time
  (or O(n) with `dict.fromkeys(nums)`, which keeps the order) and **O(n) extra space**, and it
  throws away the fact that the input is sorted.

```array
label: nums
values: 1 1 1 1 2 3
caption: deleting duplicates: the 2 and 3 shift left once per deleted 1
---
label: nums
values: 1 2 3
highlight: 1 2
caption: three deletions, three shifts each: the work adds up to O(n²)
```

## The key insight: build the answer at the front

Every kept value moves at most once, straight to its final slot, if you build the answer at the
front while you read: [read and write pointers](#/algo/learn/patterns/same-direction-and-one-per-sequence).
`write` is the length of the answer so far, so `nums[write - 1]` is the last value kept. A value
is new exactly when it differs from that one.

`nums = [-2, -2, 0, 1, 1, 1, 4, 4]`:

```array
label: nums
values: -2 -2 0 1 1 1 4 4
pointers: write=1 read=1
highlight: 0
caption: nums[0] is always kept. -2 equals the last kept value (-2): skip
---
label: nums
values: -2 0 0 1 1 1 4 4
pointers: write=2 read=2
highlight: 0 1
caption: 0 differs from -2: copy it to nums[1], write = 2
---
label: nums
values: -2 0 1 1 1 1 4 4
pointers: write=3 read=3
highlight: 0..2
caption: 1 differs from 0: copy to nums[2], write = 3
---
label: nums
values: -2 0 1 1 1 1 4 4
pointers: write=3 read=5
highlight: 0..2
caption: the next two 1s equal the last kept value: skip both
---
label: nums
values: -2 0 1 4 1 1 4 4
pointers: write=4 read=7
highlight: 0..3
caption: 4 is new: copy to nums[3]. The last 4 is skipped. k = 4
```

Comparing with `nums[write - 1]` (the last value kept) or with `nums[read - 1]` (the previous
element read) gives the same answer here, since both hold the value of the current run. The first
form is the one that generalizes: in
[Remove Duplicates from Sorted Array II](#/algo/problem/a59_remove_duplicates_from_sorted_array_ii)
the comparison with the answer built so far is what makes "at most two copies" work.

## The solution

```solution
```

**Why it's correct.** `nums[0..write-1]` always holds the distinct values among the elements read
so far, in order. A new element either repeats the last of them (skip it) or is larger than all of
them, because the input is sorted (append it). And `write <= read` at every step, so a write only
lands on an element that was already read.

## Complexity

- **Time: O(n).** One pass; each element is compared once and copied at most once.
- **Space: O(1).** Two indices.

These tests can't separate this from deleting with `del nums[i]` (the O(n²) shifting runs in C
and finishes in milliseconds at these sizes), so they only check that the answer is right. The
interviewer still expects the single O(n) pass.

## Pitfalls and variations

- **Starting `write` at 0** and comparing with `nums[write - 1]` reads `nums[-1]`, the last
  element, in Python. Keep the first element by starting at 1 (the array is never empty here; if
  it could be, return 0 first).
- **Deleting while iterating with `for i in range(len(nums))`:** the list gets shorter and the
  loop runs past its end, or skips the element that slid into place.
- **Returning the number of duplicates removed** instead of the number kept.
- **Unsorted input:** adjacent comparison no longer works. Use a set of seen values (O(n) space),
  or sort first if the order doesn't matter.
- **At most two copies of each value:**
  [Remove Duplicates from Sorted Array II](#/algo/problem/a59_remove_duplicates_from_sorted_array_ii)
  compares with `nums[write - 2]` instead.
- **Remove duplicates from a sorted linked list:** the same idea, unlinking a node when its value
  equals the previous one, with no shifting at all.
