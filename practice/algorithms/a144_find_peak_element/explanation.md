## Understand the problem

Picture the array as a mountain range, with a cliff down to minus infinity at each end. A peak is
any summit: higher than the ground on both sides. Example 2 has three:

```mermaid
xychart-beta
  title "Example 2: summits at indices 0, 2 and 4"
  x-axis "index" ["0", "1", "2", "3", "4", "5"]
  y-axis "value" 0 --> 9
  line [5, 1, 6, 2, 8, 0]
```

**A peak always exists.** The global maximum is one: nothing is bigger than it, and neighbors are
never equal. So the question is not whether, but how fast.

Cases to say out loud (and to [clarify](#/algo/learn/approach/clarify-and-work-examples) with
the interviewer: "any peak" means you may return whichever you find first):

- **One element**: `[7]` → `0`. Both neighbors are minus infinity.
- **Only rising**: `[3, 5, 8, 12]` → the last index (Example 3).
- **Only falling**: `[40, 30, 20, 10]` → `0`.
- **A valley**: `[5, 3, 1, 2, 4]` has peaks at both ends and none inside.
- **Huge values**: up to `2^31 - 1`. A solution that pads the ends with "minus infinity" must use
  a value smaller than every input.

## Brute force: scan

Walk right until the values stop rising. The element before the first drop is a peak, and if
there is no drop, the last element is:

```python
for i in range(len(nums) - 1):
    if nums[i] > nums[i + 1]:
        return i
return len(nums) - 1
```

This works because every element before `i` was rising, so `nums[i]` beats its left neighbor too.
**O(n) time**, O(1) space. `nums.index(max(nums))` is also O(n).

With at most 1,000 values, a scan takes microseconds, so the tests can't time the difference. The
problem asks for O(log n), and that is the point of the question.

## The key insight: walk uphill

The array isn't sorted, so this isn't a search for a value. But one comparison still tells you
where a peak must be. Look at `nums[mid]` and its right neighbor:

- **`nums[mid] < nums[mid + 1]`: you're on an uphill slope.** Keep walking right from `mid + 1`.
  Either the values rise all the way to the end, and the last element is a peak (the cliff is
  below it), or they drop somewhere, and the element just before the first drop is a peak. Either
  way there is a peak **right of `mid`**.
- **`nums[mid] > nums[mid + 1]`: you're on a downhill slope.** By the same argument walking left
  from `mid`, there is a peak **at `mid` or left of it**.

So each comparison throws away half the range, as in a [binary
search](#/algo/learn/patterns/binary-search), and the uphill side is always the one to keep.

Example 2, `[5, 1, 6, 2, 8, 0]`:

```array
label: nums
values: 5 1 6 2 8 0
pointers: lo=0 mid=2 hi=5
caption: 6 > 2, downhill: a peak is at mid or left of it. hi = 2
---
label: nums
values: 5 1 6 2 8 0
pointers: lo=0 mid=1 hi=2
dim: 3..5
caption: 1 < 6, uphill: a peak is right of mid. lo = 2
---
label: nums
values: 5 1 6 2 8 0
pointers: lo=2 hi=2
dim: 0..1 3..5
highlight: 2
caption: lo == hi: index 2 (6) is a peak
```

The search threw away the peaks at 0 and 4. That's fine: it only promised to keep **one** peak
in range. Example 3, `[3, 5, 8, 12]`, climbs all the way:

```array
label: nums
values: 3 5 8 12
pointers: lo=0 mid=1 hi=3
caption: 5 < 8, uphill: lo = 2
---
label: nums
values: 3 5 8 12
pointers: lo=2 mid=2 hi=3
dim: 0..1
caption: 8 < 12, uphill: lo = 3
---
label: nums
values: 3 5 8 12
pointers: lo=3 hi=3
dim: 0..2
highlight: 3
caption: lo == hi: the last element is a peak
```

## The solution

```solution
```

**Why it's correct.** The loop keeps a stronger promise than "a peak is in range": **the range
is entered uphill and left downhill**. That is, `nums[lo - 1] < nums[lo]` (or `lo == 0`, where
the left neighbor is minus infinity), and `nums[hi] > nums[hi + 1]` (or `hi` is the last index).
Under that promise, the largest value in `nums[lo..hi]` is a peak of the whole array: everything
next to it inside the range is smaller, and the values just outside are smaller than the ends.

Both updates keep the promise. `lo = mid + 1` happens when `nums[mid] < nums[mid + 1]`, which is
exactly "entered uphill" at the new `lo`. `hi = mid` happens when `nums[mid] > nums[mid + 1]`,
"left downhill" at the new `hi`. When `lo == hi` the range is one element, entered uphill and
left downhill: a peak.

**No sentinels needed.** The loop runs while `lo < hi`, and `mid` rounds down, so `mid < hi` and
`mid + 1` is always a real index. The minus-infinity ends are never read; they only appear in
the proof.

**Binary search without a sorted array.** "Is `nums[i] < nums[i + 1]`?" is not monotonic: in
Example 2 it reads no, yes, no, yes, no. The search works anyway because of the promise above,
not because the answers flip once. That's the general idea behind binary search: any test that
tells you which half still holds an answer.

## Complexity

- **Time: O(log n).** The range halves every step: at most 10 steps for 1,000 values.
- **Space: O(1).**

## Pitfalls and variations

- **Comparing `mid` with both neighbors.** Correct, but you need bounds checks at both ends, and
  it doesn't tell you which way to go when `mid` isn't a peak. Comparing with `mid + 1` alone is
  enough.
- **`while lo <= hi` with `hi = mid`.** When `lo == hi`, `mid + 1` can be past the end, and
  `hi = mid` stops shrinking the range.
- **Padding with a sentinel.** `[-inf] + nums + [-inf]` costs O(n) to build, and in Java or C++
  the natural sentinel, `Integer.MIN_VALUE` or `INT_MIN`, is a legal value in the usual version
  of this problem (down to `-2^31`). A peak of `INT_MIN` next to a sentinel `INT_MIN` isn't
  "strictly larger". The neighbor comparison above avoids the issue.
- **Keeping the downhill side.** It may hold no peak at all: in `[1, 2, 3, 4]`, `mid = 1` is
  uphill, and `[1, 2]`, left of the slope, holds no peak of the array.
- **[Test](#/algo/learn/approach/test-it)** one element, two elements both ways, only rising and
  only falling.
- **Follow-up: equal neighbors allowed.** Then `nums[mid] == nums[mid + 1]` gives no direction:
  `[1, 2, 1, 1, 1, 1]` and `[1, 1, 1, 1, 2, 1]` look the same at indices 2 and 3, yet their only
  peaks are on opposite sides. The worst case becomes O(n).
- **Follow-up: a mountain array** (Peak Index in a Mountain Array), which rises then falls with
  exactly one peak. Now the test is monotonic, and this same code returns the one peak.
- **Follow-up: a 2D grid** (Find a Peak Element II), a cell larger than its four neighbors.
  Binary-search the rows: find the largest value in the middle row, and move toward a neighbor
  above or below it that is larger. O(n log m) for m rows and n columns.
- **Follow-up: the highest peak.** That's the global maximum, and it needs O(n): any element you
  don't look at could be it.

The same "move toward the half that must hold the answer" step drives
[Find Minimum in Rotated Sorted Array](#/algo/problem/a141_find_minimum_in_rotated_sorted_array).
