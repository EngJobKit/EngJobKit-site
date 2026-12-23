## Understand the problem

Rotating a sorted array leaves two sorted **runs**: the larger values first, then the smaller
ones. The minimum is where the second run starts, the one place where a value is smaller than
the value before it. (If the array isn't rotated there is no second run, and the minimum is
`nums[0]`.)

```array
label: sorted
values: 1 3 5 7 9
highlight: 3..4
caption: before: the last two values move to the front
---
label: rotated
values: 7 9 1 3 5
highlight: 2
caption: after: runs 7 9 and 1 3 5. The minimum starts the second run
```

Cases to say out loud:

- **Not rotated**: `[3, 6, 9, 12]` → 3, at index 0 (Example 3).
- **One element moved**: the minimum is the last element (Example 2).
- **All but one moved**: `[9, -3, 0, 4]`, the minimum is at index 1.
- **One or two elements**: `[4]`, `[2, 1]`, `[1, 2]`. Off-by-one bugs show here.

## Brute force

`min(nums)`, or a scan for the one drop `nums[i] < nums[i - 1]`: **O(n)** time, O(1) space.

With at most 5,000 values, `min` finishes in a few microseconds, so the tests can't time the
difference. The problem asks for O(log n), and that is what the interviewer is checking.

## The key insight: compare with the last element

[Search in Rotated Sorted Array](#/algo/problem/a38_search_in_rotated_sorted_array) tells the runs
apart by comparing values with `nums[0]`. For the minimum, the **last** element is the better
yardstick:

- every value of the first run is **larger** than `nums[-1]` (the first run holds the larger
  values, and `nums[-1]` is in the second run), and
- every value of the second run is **at most** `nums[-1]` (the run is sorted and ends there).

So the question "is `nums[i] <= nums[-1]`?" reads no, no, ..., no, yes, ..., yes along the array,
and the minimum is the **first yes**. If the array isn't rotated, every answer is yes, and the
first yes is index 0: no special case needed.

```grid
rowlabels: nums "<= 3?"
5 7 9 1 3
no no no yes yes
highlight: 0,3 1,3
caption: Example 1: the answers flip once, at the minimum
```

Finding the first yes of a monotonic question is the boundary search from
[Koko Eating Bananas](#/algo/problem/a45_koko_eating_bananas) and the
[patterns page](#/algo/learn/patterns/searching-a-sorted-array), here over indices: keep the
answer in `[lo, hi]`; if `mid` says yes, the answer is `mid` or to its left (`hi = mid`);
otherwise it is to the right (`lo = mid + 1`). `hi` starts at `len(nums) - 1`, not one past the
end, because the last element always answers yes.

Example 1, `[5, 7, 9, 1, 3]`, comparing with 3:

```array
label: nums
values: 5 7 9 1 3
pointers: lo=0 mid=2 hi=4
caption: 9 > 3: mid is in the first run, so the minimum is right of it. lo = 3
---
label: nums
values: 5 7 9 1 3
pointers: lo=3 mid=3 hi=4
dim: 0..2
caption: 1 <= 3: mid is in the second run, the minimum is mid or left. hi = 3
---
label: nums
values: 5 7 9 1 3
pointers: lo=3 hi=3
dim: 0..2 4
highlight: 3
caption: lo == hi: the minimum is nums[3] = 1
```

Example 3, not rotated, compares with 12. Every value answers yes, so `hi` walks left to 0:

```array
label: nums
values: 3 6 9 12
pointers: lo=0 mid=1 hi=3
caption: 6 <= 12: hi = 1
---
label: nums
values: 3 6 9 12
pointers: lo=0 mid=0 hi=1
dim: 2..3
caption: 3 <= 12: hi = 0
---
label: nums
values: 3 6 9 12
pointers: lo=0 hi=0
dim: 1..3
highlight: 0
caption: lo == hi: the minimum is nums[0] = 3
```

## The solution

```solution
```

**Why it's correct.** The minimum's index is always in `[lo, hi]`. At the start that's the whole
array. If `nums[mid] <= nums[-1]`, `mid` is in the second run (or the array isn't rotated), and
the second run's smallest value is at its start, at or left of `mid`: `hi = mid` keeps it. If
`nums[mid] > nums[-1]`, `mid` is in the first run, which lies entirely left of the minimum:
`lo = mid + 1` keeps it. Because `mid` rounds down, `mid < hi` while `lo < hi`, so both branches
shrink the range, and the loop ends with `lo == hi` at the minimum.

**The common textbook form** compares with `nums[hi]` instead of `nums[-1]`:
`if nums[mid] > nums[hi]: lo = mid + 1 else: hi = mid`. It is the same algorithm: `hi` only ever
moves to an index that answered yes, so within `[lo, hi]`, comparing with `nums[hi]` gives the
same answers as comparing with `nums[-1]`.

## Complexity

- **Time: O(log n).** The range halves each step: at most 13 steps for 5,000 values.
- **Space: O(1).**

## Pitfalls and variations

- **Comparing with `nums[0]`.** "Is `nums[i] < nums[0]`?" also flips once, at the minimum, but
  only if the array is rotated. Unrotated, it is never true, and the search returns the last
  index. You need a check like `if nums[0] <= nums[-1]: return nums[0]` first.
- **Comparing `nums[mid]` with `nums[lo]`.** `nums[lo] < nums[mid]` means the left part is sorted,
  but the minimum might be `nums[lo]` itself (unrotated) or right of `mid`. Going right on that
  test skips the minimum of an unrotated array: `[3, 6, 9, 12]` returns 9.
- **`while lo <= hi` with `hi = mid`.** Once `lo == hi`, `mid == hi`, it answers yes, and
  `hi = mid` changes nothing: an infinite loop. With `hi = mid`, the loop is `while lo < hi`.
- **[Test](#/algo/learn/approach/test-it)** `[1]`, `[2, 1]` and `[1, 2]`: every boundary bug
  shows on one of them.
- **Follow-up: how many times was it rotated?** The index of the minimum, `lo`, is how many
  elements were moved to the front (counting a full rotation as 0).
- **Follow-up: search for a target.** Find the minimum's index first, then binary-search the run
  that can hold the target: two O(log n) searches. This is one of the approaches in
  [Search in Rotated Sorted Array](#/algo/problem/a38_search_in_rotated_sorted_array).
- **Follow-up: duplicates allowed** (Find Minimum in Rotated Sorted Array II). When
  `nums[mid] == nums[hi]`, you can't tell which run `mid` is in: in `[3, 1, 3, 3, 3]` and
  `[3, 3, 3, 1, 3]` they look the same at `lo`, `mid` and `hi`. Drop one copy with `hi -= 1` (the
  minimum survives, since `nums[mid]` has the same value) and continue. The worst case becomes
  O(n), and no algorithm can do better.
- **Follow-up: the maximum.** It sits just before the minimum: `nums[lo - 1]` (index -1, the last
  element, when `lo == 0`).
