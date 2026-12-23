## Understand the problem

The list is sorted and has no repeats, so each value has at most one index. We return that index,
or `-1`. In Example 1 the target 12 is at index 4; in Example 2 the target 5 falls in the gap
between 3 and 8, so the answer is `-1`.

Cases to say out loud before coding:

- **One element**: `[6]` with target 6 → `0`, with target 2 → `-1`.
- **The target at either end**: index 0 or index `len(nums) - 1`. Off-by-one bugs show here.
- **The target outside the range**: smaller than `nums[0]` or larger than `nums[-1]`.
- **Negative values**: nothing special, but worth one test.

## Brute force: scan

```python
for i, x in enumerate(nums):
    if x == target:
        return i
return -1
```

**O(n) time**, O(1) space. It works on any list, sorted or not, which is the hint that it wastes
the one fact we were given. (`nums.index(target)` is the same scan, and raises an error instead of
returning `-1`.)

With at most 10,000 values a scan finishes in well under a millisecond, so the tests can't time
the difference. The problem asks for O(log n), and that is what the interviewer is checking.

## The key insight: halve the range with one comparison

Look at the middle element. Because the list is sorted, one comparison with `target` tells you
which half can't contain it:

- `nums[mid] == target`: found it.
- `nums[mid] < target`: everything at or left of `mid` is smaller still. Discard it.
- `nums[mid] > target`: everything at or right of `mid` is larger still. Discard it.

Keep the part that's left in `[lo, hi]` and repeat. The loop keeps one promise: **if the target is
in `nums`, its index is between `lo` and `hi`**. Each step keeps the promise and shrinks the range.

Example 1, searching for 12:

```array
label: nums
values: -4 0 3 8 12 17
pointers: lo=0 mid=2 hi=5
caption: nums[2] = 3 < 12: the target is right of mid, so lo = 3
---
label: nums
values: -4 0 3 8 12 17
pointers: lo=3 mid=4 hi=5
dim: 0..2
caption: nums[4] = 12: return 4
```

Example 2, searching for 5. The range shrinks until it is empty:

```array
label: nums
values: -4 0 3 8 12 17
pointers: lo=0 mid=2 hi=5
caption: nums[2] = 3 < 5: lo = 3
---
label: nums
values: -4 0 3 8 12 17
pointers: lo=3 mid=4 hi=5
dim: 0..2
caption: nums[4] = 12 > 5: hi = 3
---
label: nums
values: -4 0 3 8 12 17
pointers: lo=3 mid=3 hi=3
dim: 0..2 4..5
caption: nums[3] = 8 > 5: hi = 2
---
label: nums
values: -4 0 3 8 12 17
pointers: hi=2 lo=3
dim: 0..5
caption: lo > hi: no index can hold 5, so return -1
```

```mermaid
flowchart TD
  S["lo = 0, hi = len(nums) - 1"] --> L{"lo <= hi?"}
  L -->|no| N["return -1"]
  L -->|yes| M["mid = (lo + hi) // 2"]
  M --> C{"compare nums[mid]<br/>with target"}
  C -->|equal| F["return mid"]:::good
  C -->|smaller| R["lo = mid + 1"]
  C -->|larger| G["hi = mid - 1"]
  R --> L
  G --> L
```

## The solution

```solution
```

**Why it's correct.** At the start the range is the whole list, so the promise holds. Each branch
discards only indices whose values are on the wrong side of `target`, so it still holds after the
update. Both updates move past `mid`, so the range shrinks by at least one each step and the loop
ends. If it ends without returning, the range is empty: by the promise, `target` isn't in `nums`.

**Closed range, so `<=`.** `hi` is the last index that could still hold the target, not one past
it. When `lo == hi` there is one candidate left, and it still has to be checked, so the loop runs
while `lo <= hi`. The [patterns page](#/algo/learn/patterns/searching-a-sorted-array) shows the
other common form, a half-open range `[lo, hi)` with `while lo < hi` and `hi = mid`. Either is
fine; mixing them is the bug.

## Complexity

- **Time: O(log n).** Each step at least halves the range, so 10,000 values take at most 14 steps
  (2^14 = 16,384). A billion would take 30. See
  [why log n is so small](#/algo/learn/complexity/why-log-n-is-so-small).
- **Space: O(1).** Three indices. A recursive version uses O(log n) stack for the same work.

## Pitfalls and variations

- **`while lo < hi` with `hi = len(nums) - 1`.** The last candidate is never checked: `[6]` with
  target 6 returns `-1`.
- **`hi = mid` or `lo = mid` in the closed form.** Once `lo == hi` (or `hi == lo + 1` with
  `lo = mid`), the range stops shrinking and the loop never ends.
- **Overflow.** `(lo + hi) // 2` is safe in Python. In Java and C++ `lo + hi` can overflow an int
  on huge arrays; write `lo + (hi - lo) / 2`.
- **[Test](#/algo/learn/approach/test-it) on lengths 1 and 2**, with the target at each end and
  missing on each side. That covers every boundary.
- **Follow-up: where would it go?** When the loop ends without finding the target, `lo` is the
  index where it would be inserted. That is [Search Insert Position](#/algo/problem/a143_search_insert_position).
- **Follow-up: duplicates.** Return the first or last copy: keep searching after a match instead
  of returning. See [Find First and Last Position](#/algo/problem/a145_find_first_and_last_position_of_element_in_sorted_array).
- **Follow-up: an array of unknown length.** Double `hi` (1, 2, 4, 8, ...) until `nums[hi]` passes
  the target, then binary-search `[hi // 2, hi]`. Still O(log n).
- **In Python**, `bisect.bisect_left(nums, target)` returns the first index whose value is at least
  `target`; check that it is in range and holds `target`. Interviewers usually want the loop
  written out first.

The same loop, with a twist in the comparison, handles a rotated array:
[Search in Rotated Sorted Array](#/algo/problem/a38_search_in_rotated_sorted_array).
