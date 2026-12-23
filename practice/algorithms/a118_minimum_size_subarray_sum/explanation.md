## Understand the problem

We want the shortest contiguous run of `nums` whose sum reaches `target` (at least, not exactly),
or 0 if even the whole array falls short.

| `target` | `nums` | Answer | Why |
|---|---|---|---|
| 9 | `[3, 1, 4, 1, 5, 2]` | 3 | `[4, 1, 5]` = 10; `[3, 1, 4, 1]` = 9 is longer |
| 6 | `[1, 6, 2]` | 1 | one element is enough |
| 20 | `[2, 3, 4]` | 0 | the total is 9 |
| 10 | `[1, 2, 3, 4]` | 4 | only the whole array |
| 10 | `[1, 1, 1, 10]` | 1 | the last element alone |

The detail that matters most: every number is **positive**. Adding an element to a subarray
always raises its sum, and removing one always lowers it. Ask about it if the statement didn't
say; with negative numbers the problem needs a different tool (see the variations).

## Brute force

From each start, add elements until the sum reaches `target`, then stop: longer subarrays from
that start can't be shorter.

```python
best = len(nums) + 1
for i in range(len(nums)):
    total = 0
    for j in range(i, len(nums)):
        total += nums[j]
        if total >= target:
            best = min(best, j - i + 1)
            break
return best if best <= len(nums) else 0
```

That's **O(n²)**. When `target` is close to the total of the array, almost every start runs to
the end: for 100,000 numbers, 5 billion additions.

The waste: when start `i` stops at `j`, start `i + 1` adds `nums[i + 1..j]` all over again.

## The key insight: both ends only move forwards

Because the numbers are positive:

1. **Growing never hurts.** If `nums[l..r]` reaches `target`, so does any subarray containing it.
2. **The best start never moves back.** Let `L(r)` be the latest start with
   `sum(nums[L(r)..r]) >= target`, which gives the shortest qualifying subarray ending at `r`.
   For a later end `r' > r`, the subarray `nums[L(r)..r']` contains `nums[L(r)..r]`, so it still
   qualifies, and `L(r') >= L(r)`.

So keep one window and a running sum. Move `right` forwards, adding `nums[right]`. While the sum
is at least `target`, record the length, subtract `nums[left]` and move `left` forwards. It's the
"shortest window" form of the [sliding window](#/algo/learn/patterns/sliding-window), the same
shape as [Minimum Window Substring](#/algo/problem/a30_minimum_window_substring) with a sum in
place of letter counts.

Example 1, `target = 9`:

```array
label: nums
values: 3 1 4 1 5 2
pointers: left=0 right=3
highlight: 0..3
caption: sum 9 reaches the target: record 4, then drop the 3 (sum 6)
---
label: nums
values: 3 1 4 1 5 2
pointers: left=1 right=4
highlight: 1..4
dim: 0
caption: add 5: sum 11. Record 4, drop the 1 (sum 10)
---
label: nums
values: 3 1 4 1 5 2
pointers: left=2 right=4
highlight: 2..4
dim: 0 1
caption: sum 10 still reaches 9: record 3, the best. Drop the 4 (sum 6)
---
label: nums
values: 3 1 4 1 5 2
pointers: left=3 right=5
highlight: 3..5
dim: 0..2
caption: add 2: sum 8 < 9, and nums is finished. The answer is 3
```

The same run as a table:

| `right` | Adds | Sum | Window(s) recorded | `left` after |
|---|---|---|---|---|
| 0, 1, 2 | 3, 1, 4 | 8 | | 0 |
| 3 | 1 | 9 | `[3, 1, 4, 1]` (4) | 1 |
| 4 | 5 | 11 | `[1, 4, 1, 5]` (4), `[4, 1, 5]` (3) | 3 |
| 5 | 2 | 8 | | 3 |

## The solution

```solution
```

**Why it's correct.** For each `right`, the inner loop moves `left` exactly to `L(right) + 1`,
recording the window at `L(right)` on the way, so the shortest qualifying window ending at each
`right` is recorded. The overall shortest ends at some `right`.

What to watch for:

- **`while`, not `if`.** One large new element can let the window drop several old ones. With an
  `if`, `target = 10` and `[1, 1, 1, 10]` records 4, drops a single 1, and ends there, never
  reaching the answer, 1.
- **"None found"** must come back as 0. Start `best` above any real length (`n + 1` or infinity)
  and convert at the end.
- **The total can be large.** Here it's at most 10^9, fine for a 32-bit int in Java and C++, but
  say so; with bigger values use a 64-bit sum.

## Complexity

- **Time: O(n).** `right` moves n times and `left` at most n times in total, each step O(1). The
  inner loop can run long once, but its runs add up to at most n over the whole pass
  ([amortized analysis](#/algo/learn/complexity/amortized-analysis)).
- **Space: O(1).** A sum and two indices.

## The O(n log n) follow-up: prefix sums and binary search

The subarray `nums[i..j-1]` has sum `prefix[j] - prefix[i]`, where `prefix[j]` is the sum of the
first `j` numbers ([prefix sums](#/algo/learn/patterns/prefix-sums-and-products)). It reaches
`target` when `prefix[i] <= prefix[j] - target`. With positive numbers the prefix sums strictly
increase, so for each end `j` a [binary search](#/algo/learn/patterns/binary-search) finds the
latest such `i`:

```python
prefix = [0]
for x in nums:
    prefix.append(prefix[-1] + x)
best = len(nums) + 1
for j in range(1, len(prefix)):
    # The latest start i with prefix[i] <= prefix[j] - target, or -1 if there is none.
    i = bisect.bisect_right(prefix, prefix[j] - target) - 1
    if i >= 0:
        best = min(best, j - i)
return best if best <= len(nums) else 0
```

That's O(n log n) time and O(n) space: worse than the window on both counts, but it's the answer
to the follow-up, and the idea (binary search over sorted prefix sums) carries over to problems
where a window doesn't fit.

## Pitfalls and variations

- **Negative numbers break the window.** Shrinking might *raise* the sum, so "shrink while the sum
  is big enough" is no longer safe, and the prefix sums are no longer sorted. The shortest
  subarray with sum at least `k` then needs a monotonic deque over the prefix sums, the structure
  from [Sliding Window Maximum](#/algo/problem/a117_sliding_window_maximum).
- **Exactly `target`** instead of at least: with positive numbers the same window works (shrink
  while the sum is over `target`). With negatives, count subarrays with prefix sums in a hash map.
- **The longest subarray with sum at most `target`** is the mirror image: grow, shrink *until*
  the sum fits again, then record, the pattern of
  [Max Consecutive Ones III](#/algo/problem/a122_max_consecutive_ones_iii).
- **Return the subarray** rather than its length: record `left` along with the best length.
