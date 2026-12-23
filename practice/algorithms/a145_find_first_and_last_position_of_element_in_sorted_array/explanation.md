## Understand the problem

Because `nums` is sorted, all copies of `target` sit together in one **run**. We want both ends of
that run, or `[-1, -1]` if the run is empty.

Cases to say out loud:

- **Empty array**: `[]` → `[-1, -1]`.
- **One copy**: first and last are the same index, `[i, i]`.
- **The whole array is the target**: `[0, len(nums) - 1]` (Example 3).
- **The run at either end**: it starts at index 0, or ends at the last index.
- **Absent**: below everything, above everything, or in a gap (Example 2).

## Brute force

Scan for the first copy and keep going to the last one: **O(n)**. The tempting improvement is to
binary-search for *any* copy, then walk left and right to the ends of the run. That's
O(log n + k) for a run of length k, which is still **O(n)** when most of the array is the target,
as in Example 3. Interviewers ask this problem to see whether you notice that.

With up to 10^5 values, even a scan takes about a millisecond, so the tests can't time the
difference. The problem asks for O(log n), and that is what the interviewer is checking.

## The key insight: two boundaries, two searches

Ask two yes-or-no questions at every index. Each reads no, ..., no, yes, ..., yes along a sorted
array, so each has a first yes, and the run sits between them:

```grid
rowlabels: nums ">= 3?" "> 3?"
1 3 3 3 6 9
no yes yes yes yes yes
no no no no yes yes
highlight: 1,1 2,4
caption: first >= 3 at index 1, first > 3 at index 4: the 3s span indices 1..3
```

- **first** = the first index with `nums[i] >= target`.
- **last** = (the first index with `nums[i] > target`) - 1.

Each is the boundary search from
[Search Insert Position](#/algo/problem/a143_search_insert_position), run twice. The values are
integers, so "greater than `target`" is the same as "at least `target + 1`", and one helper,
`first_at_least(x)`, does both searches. Unlike the
[Binary Search](#/algo/problem/a139_binary_search) loop, it **doesn't stop when it sees the
target**: on a yes it keeps the left part (`hi = mid`), so it slides to the start of the run.

The first search on Example 1, for `x = 3`:

```array
label: nums
values: 1 3 3 3 6 9
pointers: lo=0 mid=3 hi=6
caption: 3 >= 3, yes. A 3, but maybe not the first: hi = 3
---
label: nums
values: 1 3 3 3 6 9
pointers: lo=0 mid=1 hi=3
dim: 3..5
caption: 3 >= 3, yes: hi = 1
---
label: nums
values: 1 3 3 3 6 9
pointers: lo=0 mid=0 hi=1
dim: 1..5
caption: 1 >= 3, no: lo = 1. Now lo == hi, so first = 1
```

The second, for `x = 4`:

```array
label: nums
values: 1 3 3 3 6 9
pointers: lo=0 mid=3 hi=6
caption: 3 >= 4, no: lo = 4
---
label: nums
values: 1 3 3 3 6 9
pointers: lo=4 mid=5 hi=6
dim: 0..3
caption: 9 >= 4, yes: hi = 5
---
label: nums
values: 1 3 3 3 6 9
pointers: lo=4 mid=4 hi=5
dim: 0..3 5
caption: 6 >= 4, yes: hi = 4. lo == hi, so last = 4 - 1 = 3
```

**Absent targets.** `first_at_least(target)` always returns *something*: the spot where `target`
would go. It's a real occurrence only if that index is inside the array and holds `target`. In
Example 2, `first_at_least(4)` is 4, where `nums[4] = 6`, so the answer is `[-1, -1]` and the
second search is skipped.

```mermaid
flowchart TD
  A["first = first_at_least(target)"] --> B{"first < len(nums) and<br/>nums[first] == target?"}
  B -->|no| C["return [-1, -1]"]
  B -->|yes| D["last = first_at_least(target + 1) - 1"]
  D --> E["return [first, last]"]:::good
```

## The solution

```solution
```

**Why it's correct.** `first_at_least` keeps the first yes inside `[lo, hi]` and shrinks the
range every step (the [patterns page](#/algo/learn/patterns/searching-a-sorted-array) walks
through it), so it returns the first index whose value is at least `x`, or `len(nums)`. If
`target` is present, the first value at least `target` is the first copy of `target`. Every
index from there up to the first value at least `target + 1` holds `target` (nothing fits
between two consecutive integers), so that index minus one is the last copy.

**The second search could start at `first`.** Pass `lo = first` to skip the part already known to
be smaller. It saves a step or two; the bound is the same.

## Complexity

- **Time: O(log n).** Two binary searches, each at most 17 steps for 10^5 values, whatever the
  length of the run.
- **Space: O(1).**

## Pitfalls and variations

- **Find any copy, then expand.** O(n) on long runs; see above. If you start there, say the worst
  case out loud and fix it.
- **Not checking the first result.** `first_at_least` returns an insertion point even when
  `target` is absent. Without the check, Example 2 would return `[4, 3]`.
- **`target + 1` overflow.** Fine in Python and within these constraints, but in Java or C++ with
  `target == Integer.MAX_VALUE` it wraps around. The fix that also works for non-integers: give
  the helper a flag and test `nums[mid] > x` instead of `nums[mid] >= x` for the second search.
- **Empty array.** `hi = len(nums) = 0`, the loop never runs, and `first = 0 == len(nums)` returns
  `[-1, -1]`. No special case needed, but [test](#/algo/learn/approach/test-it) it.
- **Closed-range searches that stop on a match.** The `return mid` of the plain binary search is
  what makes it land on an arbitrary copy. Either drop the early return and record the match
  (`ans = mid; hi = mid - 1` to keep looking left), or use the boundary form here.
- **In Python**, `bisect_left(nums, target)` and `bisect_right(nums, target) - 1` are exactly the
  two searches. In C++, `std::equal_range` returns both.
- **Follow-up: count the copies.** `last - first + 1`, or `bisect_right - bisect_left`: O(log n),
  however many there are.
- **Follow-up: is `target` a majority** (more than half of the array)? Find `first`, then check
  that index `first + len(nums) // 2` exists and still holds `target`: one search and one
  lookup.
- **Same search, different test.** First Bad Version, or the first day a running total passes a
  budget: any "first time a condition holds" over a sorted range is this boundary search.
