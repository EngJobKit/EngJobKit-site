## Understand the problem

Squaring keeps the order of the non-negative numbers but reverses the order of the negative ones:
-5 < -2, yet 25 > 4. So the squares of a sorted array are not sorted, but they're not random
either.

```array
label: nums
values: -5 -2 0 3 4
---
label: squares
values: 25 4 0 9 16
highlight: 0 1 2
caption: squares fall until the number closest to 0, then rise
---
label: squares
values: 25 4 0 9 16
highlight: 3 4
caption: two sorted runs: one decreasing, one increasing
```

Edge cases to check before coding:

- All non-negative, `[1, 2, 3, 10]`: the squares are already sorted.
- All negative, `[-10, -4, -2, -1]`: the squares come out exactly reversed.
- Equal absolute values, `[-3, -1, 1, 3]` → `[1, 1, 9, 9]`: both copies stay.
- One element, `[-7]` → `[49]`.

## Brute force: square, then sort

```python
return sorted(x * x for x in nums)
```

**O(n log n) time** for the sort and O(n) space for the result. This is correct and a fine first
answer. It ignores the one thing the problem gives us: `nums` is already sorted.

## The key insight: the largest square is at an end

The square of `x` grows with `|x|`, the distance from 0. In a sorted array, the number farthest
from 0 is either the first one (the most negative) or the last one (the most positive), so the
**largest square comes from one of the two ends**. Once it's placed, the same is true of what's
left.

So: a pointer at each end, compare `|nums[lo]|` with `|nums[hi]|`, write the larger square into
the **last** free slot of the result, and move that pointer inward. This is
[two pointers from both ends](#/algo/learn/patterns/two-pointers), working from the outside in,
and it's a merge of the two sorted runs above, done from their large ends.

Example 1, `[-5, -2, 0, 3, 4]`:

```array
label: nums
values: -5 -2 0 3 4
pointers: lo=0 hi=4
caption: |-5| > |4|: write 25 to result[4], move lo
---
label: nums
values: -5 -2 0 3 4
pointers: lo=1 hi=4
dim: 0
caption: |-2| < |4|: write 16 to result[3], move hi
---
label: nums
values: -5 -2 0 3 4
pointers: lo=1 hi=3
dim: 0 4
caption: |-2| < |3|: write 9 to result[2], move hi
---
label: nums
values: -5 -2 0 3 4
pointers: lo=1 hi=2
dim: 0 3 4
caption: |-2| > |0|: write 4 to result[1], move lo
---
label: nums
values: -5 -2 0 3 4
pointers: lo=2 hi=2
dim: 0 1 3 4
caption: lo = hi: the last number, 0, goes to result[0]
```

The result fills from the back, one slot per step:

```grid
collabels: 0 1 2 3 4
rowlabels: 1 2 3 4 5
_ _ _ _ 25
_ _ _ 16 25
_ _ 9 16 25
_ 4 9 16 25
0 4 9 16 25
highlight: 0,4 1,3 2,2 3,1 4,0
caption: step by step: the largest unplaced square goes to the last free slot
```

## The solution

```solution
```

Why it's correct: at every step the unplaced numbers are `nums[lo..hi]`, a sorted range, so the
one with the largest absolute value is at `lo` or `hi`. Its square is at least as large as every
other unplaced square, so it belongs in the last free slot, `write`. Each step places one number
and frees one slot, so after n steps every slot holds the right square.

What to watch for:

- **Fill from the back.** The ends give the *largest* square. Filling from the front would need
  the smallest, which sits somewhere in the middle, near 0.
- **The loop runs n times**, counted by `write`, not `while lo < hi`: with `lo < hi` the last
  number (when `lo == hi`) is never placed. With `write` counting down, `lo` and `hi` meet
  exactly at the last step.
- **Ties** (`|nums[lo]| == |nums[hi]|`) can take either end: the two squares are equal, and the
  other one goes in the next slot.

## Complexity

- **Time: O(n).** Each step places one square, with O(1) work.
- **Space: O(n)** for the result, which is the output. Extra space beyond it: O(1).

> **Interview tip.** No test here can tell this solution from the sort by time: Python's sort runs
> in C, and it notices that the squares form one falling and one rising run, so it does far fewer
> than n log n comparisons on this input. The interviewer still expects the O(n) merge, and
> asks for it as the follow-up.

## Pitfalls and variations

- **Writing to the front from the ends**, which puts the largest squares first: the result comes
  out reversed.
- **Comparing `nums[lo]` with `nums[hi]` instead of their absolute values** (or squares). `-5 < 4`,
  but its square is larger.
- **Overflow.** Squares of values up to 10^4 reach 10^8, fine in a 32-bit `int`. Values up to
  10^5 would reach 10^10: use 64-bit integers in Java and C++.
- **The other merge: from the middle out.** Find the first non-negative number with
  [binary search](#/algo/learn/patterns/binary-search), then merge outward with one pointer going
  left (through the negatives) and one going right, filling the result from the front. It's also
  O(n), with a fiddlier start.
- **Apply `a·x² + b·x + c` instead of `x²`** to a sorted array: a parabola also rises on both
  sides of its vertex (for `a > 0`), so the ends hold the largest values and the same merge works
  in O(n). For `a < 0` the ends hold the smallest values: fill from the front.
- **Merging two sorted arrays** is the same step with two separate inputs: compare the heads (or,
  for an in-place merge into the first array, the tails) and take the better one. See
  [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists) for k inputs at once.
