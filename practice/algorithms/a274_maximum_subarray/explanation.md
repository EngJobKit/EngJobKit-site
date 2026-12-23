## Understand the problem

A subarray is a contiguous run, so we choose a start and an end and add up everything between.
We want the largest such sum. Negative numbers are what make it interesting: a run can be worth
crossing a dip to reach more positive numbers on the other side, or not.

| `nums` | Answer | Why |
|---|---|---|
| `[3, -4, 2, 5, -1, 4, -7, 2]` | 10 | `[2, 5, -1, 4]`; adding the 3 also adds the -4 |
| `[5, -2, 5]` | 8 | crossing the -2 is worth it |
| `[5, -6, 5]` | 5 | crossing the -6 is not |
| `[-3, -1, -2]` | -1 | the subarray can't be empty, so take the least negative element |
| `[7]` | 7 | one element, one subarray |

Edge cases to say out loud: **all negative** (the answer is the largest element, not 0), a
single element, and zeros (which never hurt a run, so ties are fine).

## Brute force: every start and end

Fix the start, move the end right and keep a running sum, so each subarray costs O(1):

```python
best = nums[0]
for i in range(len(nums)):
    total = 0
    for j in range(i, len(nums)):
        total += nums[j]
        best = max(best, total)
return best
```

That's n(n+1)/2 subarrays: **O(n²) time**, O(1) space. With 10^5 elements it's 5 billion sums,
far too slow. (Summing each subarray from scratch would be O(n³).)

## The key insight: a negative running sum is dead weight

Ask a narrower question for each index: what is the best sum of a subarray that **ends at `i`**?
Call it `cur[i]`. A subarray ending at `i` is either `nums[i]` on its own, or some subarray
ending at `i - 1` with `nums[i]` added on. The best of the second kind uses the best subarray
ending at `i - 1`, so

```
cur[i] = max(nums[i], cur[i - 1] + nums[i])
```

and the answer is the largest `cur[i]`. Read the formula as a decision: if `cur[i - 1]` is
positive, extend it; if it's negative, throw it away and start fresh at `i`. That one choice is
the whole of **Kadane's algorithm**.

On Example 1 the run `[3, -4]` sums to -1. Anything built on top of it is 1 smaller than the same
thing without it, so the run restarts at index 2:

```array
label: nums
values: 3 -4 2 5 -1 4 -7 2
highlight: 0 1
caption: the run [3, -4] sums to -1: it can only make what follows smaller
---
label: nums
values: 3 -4 2 5 -1 4 -7 2
dim: 0 1
highlight: 2..5
caption: so start fresh at index 2: 2 + 5 - 1 + 4 = 10
```

Here is the whole pass as a table. `cur` restarts once, at index 2, and `best` keeps the highest
value `cur` ever reaches:

```grid
collabels: 0 1 2 3 4 5 6 7
rowlabels: nums cur best
3 -4 2 5 -1 4 -7 2
3 -1 2 7 6 10 3 5
3 3 3 7 7 10 10 10
highlight: 1,2 1,5 2,5
caption: at index 2, cur was -1, so max(2, -1 + 2) restarts at 2
```

### Why dropping a negative prefix is always safe

Take any best subarray `nums[l..r]`. Every prefix of it, `nums[l..k]` with `k < r`, has a sum of
at least 0. If one were negative, cutting it off would leave a subarray with a strictly larger
sum, so `nums[l..r]` wouldn't be the best. That is the exchange argument: whenever a run starts
with a negative stretch, swapping it for the shorter run without that stretch is never worse.

Kadane's restart is exactly that cut. When `cur` goes negative, every subarray ending here has a
negative sum, so no best subarray continuing past this point would start here or earlier. Put as
an invariant: after index `i`, `cur` is the best sum of a subarray ending at `i`, and `best` is
the best sum of any subarray within `nums[0..i]`. The formula above keeps the first true, and
`best = max(best, cur)` keeps the second.

This is the [greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp) story in miniature.
`cur[i]` is a [one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp) that only
ever reads the previous entry, so the table shrinks to one number carried forward: the
[running state](#/algo/learn/patterns/running-state-in-one-pass) pattern.

### The same idea with prefix sums

A subarray sum is a difference of [prefix sums](#/algo/learn/patterns/prefix-sums-and-products):
`sum(nums[i:j]) = P[j] - P[i]`. For a fixed end `j`, the best start is the one with the
**lowest** prefix sum before it. That is
[Best Time to Buy and Sell Stock](#/algo/problem/a03_best_time_to_buy_and_sell_stock) on the
prefix sums: buy at the lowest point so far, sell at the highest point after it.

```mermaid
xychart-beta
  title "Prefix sums of Example 1 (blue) and the lowest so far (amber)"
  x-axis "j" ["0", "1", "2", "3", "4", "5", "6", "7", "8"]
  y-axis "P[j]" -2 --> 10
  line [0, 3, -1, 1, 6, 5, 9, 2, 4]
  line [0, 0, -1, -1, -1, -1, -1, -1, -1]
```

The widest gap is at `j = 6`: 9 - (-1) = 10, the subarray from index 2 to index 5. Kadane's `cur`
is exactly that gap, `P[j]` minus the lowest prefix so far, and resetting `cur` happens precisely
when a new lowest prefix appears. One difference: the subarray must be non-empty, so the lowest
prefix has to come strictly before `j`. Kadane's version gets that for free.

## The solution

```solution
```

**Why it works.** By the invariant, `cur` is always the best sum of a subarray ending at the
current index. Every subarray ends somewhere, so the best of all of them is the largest `cur`
ever seen, which is `best`.

**What to watch for.**

- **Start from `nums[0]`, not 0.** With `best = 0`, Example 2 returns 0, the sum of an empty
  subarray the problem doesn't allow.
- **The restart test.** `max(nums[i], cur + nums[i])` restarts exactly when `cur < 0`, and
  `cur = max(cur, 0) + nums[i]` says the same thing. Another common form clamps after adding,
  `cur = max(0, cur + x)`, and then updates `best`: that lets `best` see an empty run worth 0,
  and it fails on all-negative input. If you clamp, update `best` before clamping.

## Complexity

- **Time: O(n).** One pass with constant work per element.
- **Space: O(1).** Two integers, instead of the brute force's pairs or a DP table.

## Pitfalls and variations

- **All negative input** is the most common bug: an answer of 0 means an empty subarray slipped
  in.
- **Return the subarray itself.** Track where the current run started (reset it with `cur`) and
  copy that start and the current index into the answer whenever `best` improves.
- **Divide and conquer.** A classic follow-up: split the array in half. The best subarray lies in
  the left half, the right half, or crosses the middle, and the crossing one is the best suffix of
  the left plus the best prefix of the right, found in O(n). That gives
  T(n) = 2T(n/2) + O(n) = **O(n log n)**: slower than Kadane, but it splits into independent
  halves, and it leads to segment trees for "best subarray in a range" queries.
- **Maximum Sum Circular Subarray.** The best run may wrap around the end. It is either a normal
  run (Kadane) or the total minus the *worst* normal run (Kadane on the minimum). If every number
  is negative, the second option would be empty, so use the first.
- **Maximum Product Subarray.** A negative times a negative is positive, so track both the
  largest and the smallest product ending here; a negative number swaps them.
- **Largest-sum submatrix.** For every pair of rows, sum each column between them into one array
  and run Kadane on it: O(rows² × cols).

See the [running state](#/algo/learn/patterns/running-state-in-one-pass) and
[greedy](#/algo/learn/patterns/greedy) patterns for more problems of this shape.
