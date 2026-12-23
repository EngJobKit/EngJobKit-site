## Understand the problem

`nums1` is a sorted array with spare room at the end: `m` real values followed by `n` free slots.
`nums2` holds `n` sorted values that need to go into that room, keeping everything sorted.

| `nums1`, `m` | `nums2` | Result |
|---|---|---|
| `[2, 5, 8, 0, 0]`, 3 | `[3, 9]` | `[2, 3, 5, 8, 9]` |
| `[4, 0, 0, 0]`, 1 | `[1, 2, 6]` | `[1, 2, 4, 6]` |
| `[0]`, 0 | `[7]` | `[7]` |
| `[1, 2, 3]`, 3 | `[]` | `[1, 2, 3]`: nothing to do |
| `[-3, 0, 0, 0, 0]`, 2 | `[0, 0, 1]` | `[-3, 0, 0, 0, 1]` |

The edge cases to ask about before coding:

- **`m = 0`:** every slot of `nums1` is free and the answer is a copy of `nums2`.
- **`n = 0`:** `nums1` is already the answer.
- **Zeros are also real values.** In the last row, `nums1` holds a real 0 at index 1. Only `m`
  says where the values end; you can't find the free slots by looking for zeros.
- **Duplicates**, inside one array or across both, are kept.

## Brute force

Copy `nums2` into the free slots and sort:

```python
nums1[m:] = nums2
nums1.sort()
```

That is correct and short, but it ignores that both halves are already sorted: **O((m + n)
log(m + n)) time**. The classic
[merge](#/algo/learn/patterns/same-direction-and-one-per-sequence) from merge sort
does better: walk both arrays from the front and repeatedly take the smaller value. It is O(m + n)
time, but it needs somewhere to write. Writing into `nums1` from the front destroys values that
haven't been read:

```array
label: nums1
values: 4 _ _ _
pointers: i=0 write=0
caption: nums2 = [1, 2, 6]. The smallest value is nums2's 1, and it goes at index 0
---
label: nums1
values: 1 _ _ _
pointers: i=0 write=1
highlight: 0
caption: but index 0 held the 4, which hasn't been placed yet: it is lost
```

So the front-to-back merge needs a copy of `nums1[:m]` first, which is **O(m) extra space**. The
interviewer wants O(m + n) time with no extra array.

## The key insight: merge from the back

The free space is at the **end** of `nums1`, so fill the end first. The largest value of all is
the larger of the two arrays' last values, and it belongs in the last slot. Then the next largest
goes in the slot before it, and so on: a merge that takes the larger value each time and writes
right to left.

Merging `[2, 5, 8]` with `[3, 9]` (Example 1). `i` and `j` point at the last unread value of each
array, `write` at the slot to fill:

```array
label: nums1
values: 2 5 8 _ _
pointers: i=2 write=4
caption: nums2 = [3, 9], j on 9. 9 > 8: write 9, move j
---
label: nums1
values: 2 5 8 _ 9
pointers: i=2 write=3
highlight: 4
caption: j on 3. 8 > 3: write 8, move i
---
label: nums1
values: 2 5 8 8 9
pointers: i=1 write=2
highlight: 3
caption: 5 > 3: write 5, move i (the old 8 at index 2 is a stale copy)
---
label: nums1
values: 2 5 5 8 9
pointers: i=0 write=1
highlight: 2
caption: 2 < 3: write nums2's 3, move j. nums2 is used up: stop
---
label: nums1
values: 2 3 5 8 9
highlight: 1
caption: the 2 at index 0 was never moved: it was already in place
```

Why this never destroys anything: there are always exactly `j + 1` values of `nums2` still to
place, so `write = i + j + 1`, and `write` stays strictly ahead of `i` as long as `nums2` has
values left. The slot being written either was free or holds a value of `nums1` that has already
been copied further right (the stale 8 and 5 above).

When `nums2` runs out, `write == i`, and the values `nums1[0..i]` are the smallest of all, sorted,
and already in their places. That's why the loop runs while `j >= 0` and needs no clean-up for
`nums1`. If `nums1` runs out first, the loop keeps copying `nums2`'s values into the front.

## The solution

```solution
```

On a tie (`nums1[i] == nums2[j]`) the code takes `nums2`'s value. Either choice gives the same
array of numbers; taking `nums2`'s on ties just keeps the condition short.

Trace Example 2, `nums1 = [4, _, _, _]` and `nums2 = [1, 2, 6]`: 6 > 4 goes to index 3; then
4 > 2, so the 4 moves to index 2 and `nums1` is used up (`i = -1`); 2 and 1 fill indices 1 and 0.

## Complexity

- **Time: O(m + n).** Every step places one value, and there are m + n slots (fewer when `nums2`
  runs out first).
- **Space: O(1).** Three indices. The free slots of `nums1` are the only room needed.

The sort-based version passes these tests too: `sort()` runs in C, so no time limit can tell it
apart from the merge at these sizes. In an interview, though, using that both inputs are sorted is
the point of the question, and the backward merge is the answer expected.

## Pitfalls and variations

- **Merging from the front** overwrites unread values of `nums1`, unless you copy `nums1[:m]`
  first (O(m) space).
- **Looping while both arrays have values**, then forgetting the leftovers of `nums2`. With
  `nums1 = [4, 0, 0, 0]` and `nums2 = [1, 2, 6]`, `nums1` runs out first and 1 and 2 must still be
  copied. Leftovers of `nums1` need nothing.
- **Reading `nums1[i]` with `i = -1`.** In Python that silently reads the last element, so the
  condition must check `i >= 0` first.
- **Finding the end of `nums1` by looking for zeros.** Zeros can be real values; use `m`.
- **Merge two sorted linked lists:** the same front-to-back merge, with no space problem, because
  relinking nodes doesn't overwrite anything.
- **Merge k sorted arrays:** a heap holding the smallest unread value of each, as in
  [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists).
- **Squares of a sorted array** (`[-4, -1, 0, 3]` becomes `[0, 1, 9, 16]`): the largest square is
  at one of the two ends, so two pointers from both ends fill the output from the back, the same
  "largest first, write right to left" idea.
