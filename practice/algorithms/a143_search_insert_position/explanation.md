## Understand the problem

The two cases, found and not found, have one answer: **the number of values smaller than
`target`**. In Example 1, two values (2 and 5) are below 8, and 8 sits at index 2. In Example 2,
three values are below 10, so 10 would go in at index 3. In Example 3 all four are below 20: index
4, one past the end.

Equivalently, the answer is the **first index whose value is at least `target`**, or `len(nums)`
if there is none. That "first index at or above" is called the *lower bound*.

Cases to say out loud:

- **Smaller than everything**: `[2, 5, 8, 13]` with target 1 → `0`.
- **Larger than everything**: → `len(nums)` (Example 3). An answer can be an index that doesn't
  exist yet.
- **Equal to the first or the last value**: `0` or `len(nums) - 1`.
- **One element**: `[4]` with target 3, 4 or 5 → `0`, `0`, `1`.

## Brute force: scan

```python
for i, x in enumerate(nums):
    if x >= target:
        return i
return len(nums)
```

**O(n) time**, O(1) space. It's correct, and with at most 10,000 values it is fast enough that the
tests can't time the difference. The problem asks for O(log n), so the interviewer wants a binary
search.

## The key insight: search for a boundary, not a value

Ask "is `nums[i] >= target`?" for every index. Since `nums` is sorted, the answers are no, no,
..., no, yes, ..., yes, and the answer to the problem is the first yes:

```grid
rowlabels: nums ">= 10?"
2 5 8 13
no no no yes
highlight: 0,3 1,3
caption: Example 2: the first yes is at index 3
```

[Binary Search](#/algo/problem/a139_binary_search) looks for a value and stops when it finds it.
Here we look for the place where the answers flip, which exists whether or not `target` does.
That's the boundary-search template from the
[patterns page](#/algo/learn/patterns/searching-a-sorted-array), used with a **half-open range**:
`hi` starts at `len(nums)`, one past the end, because "no yes at all" is a valid answer. The
promise: the first yes is always in `[lo, hi]`.

- If `nums[mid] >= target`, `mid` is a yes: the first yes is `mid` or to its left. `hi = mid` (not
  `mid - 1`: `mid` may be the answer).
- Otherwise `mid` is a no, and so is everything to its left: `lo = mid + 1`.

Example 2, target 10:

```array
label: nums
values: 2 5 8 13
pointers: lo=0 mid=2 hi=4
caption: 8 >= 10? No: the first yes is right of mid. lo = 3
---
label: nums
values: 2 5 8 13
pointers: lo=3 mid=3 hi=4
dim: 0..2
caption: 13 >= 10? Yes: the first yes is mid or left of it. hi = 3
---
label: nums
values: 2 5 8 13
pointers: lo=3 hi=3
dim: 0..2
highlight: 3
caption: lo == hi: insert at index 3
```

Example 3, target 20. Every answer is no, so `lo` runs off the end, which is the right answer:

```array
label: nums
values: 2 5 8 13
pointers: lo=0 mid=2 hi=4
caption: 8 >= 20? No: lo = 3
---
label: nums
values: 2 5 8 13
pointers: lo=3 mid=3 hi=4
dim: 0..2
caption: 13 >= 20? No: lo = 4
---
label: nums
values: 2 5 8 13
pointers: lo=4 hi=4
dim: 0..3
caption: lo == hi == 4: insert at the end
```

## The solution

```solution
```

**Why it's correct.** The first yes (or `len(nums)`) is always in `[lo, hi]`: true at the start,
and each update keeps it, since `hi = mid` keeps a yes and `lo = mid + 1` skips only nos. `mid`
rounds down, so `mid < hi` while `lo < hi`, and both updates shrink the range. The loop ends at
`lo == hi`, the first yes. If `target` is present, the first value at or above it is `target`
itself, so the same index answers the "found" case.

**The closed loop works too.** Run the [Binary Search](#/algo/problem/a139_binary_search) loop
(`while lo <= hi`, `hi = mid - 1`) and return `lo` instead of `-1` when it ends. On exit, every
index below `lo` held a smaller value and every index above `hi` a larger one, so `lo` is where
`target` belongs. Know both forms. The half-open one also handles duplicates, because it never stops early on
a match.

## Complexity

- **Time: O(log n).** At most 14 steps for 10,000 values.
- **Space: O(1).**

## Pitfalls and variations

- **`hi = len(nums) - 1` with this loop.** Then `len(nums)` can never be returned, and Example 3
  gives 3.
- **`hi = mid - 1` on a yes.** `mid` itself may be the first yes, and skipping it loses the
  answer: `[1, 3]` with target 3 checks index 1 (a yes), sets `hi = 0`, and returns 0. Keep the
  updates paired with the loop, and [test](#/algo/learn/approach/test-it) on one- and
  two-element lists.
- **`>` instead of `>=`.** That finds the first value strictly above `target`, which is the
  insert position after any copies of it. For a present `target` it returns its index plus one.
- **In Python**, this function is `bisect.bisect_left(nums, target)`. Say so, and write the loop
  anyway: it's what's being tested.
- **Follow-up: duplicates.** With repeated values, `>=` gives the first copy and `>` the position
  after the last copy. Together they give
  [Find First and Last Position](#/algo/problem/a145_find_first_and_last_position_of_element_in_sorted_array).
- **Follow-up: insert and keep it sorted.** Finding the spot is O(log n), but inserting into an
  array shifts everything after it: O(n) (`bisect.insort`). For many inserts, a balanced tree or a
  heap is the right structure.
