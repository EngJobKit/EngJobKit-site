## Understand the problem

Count the pairs (start, end) whose subarray adds up to `k`. The values can be negative, and so can
`k`, which rules out the usual tricks for sums. Two subarrays with the same values at different
positions are different answers.

- `[1, 1, 1, 1]`, `k = 2` → 3: `[1, 1]` at three positions.
- `[0, 0, 0]`, `k = 0` → 6: every one of the 3 + 2 + 1 subarrays sums to 0.
- `[3, 4]`, `k = 3` → 1: just `[3]`, which starts at index 0 (remember this one later).
- `[1, 2, 3]`, `k = 7` → 0.

## Brute force: every start, every end

Fix a start `i`, extend the end `j` and keep a running sum, so each subarray costs O(1):

```python
count = 0
for i in range(len(nums)):
    total = 0
    for j in range(i, len(nums)):
        total += nums[j]
        if total == k:
            count += 1
return count
```

There are n(n+1)/2 subarrays, so this is **O(n²) time**, O(1) space: 2 × 10^8 steps for
n = 2 × 10^4. (Summing each subarray from scratch would be O(n³).) Note that it can't stop early
when `total` passes `k`: a negative number later can bring it back.

## Why a sliding window doesn't work

With only positive numbers, a [sliding window](#/algo/learn/patterns/sliding-window) solves this:
grow the window while its sum is below `k`, shrink it from the left while it's above. That relies
on growing always increasing the sum. Negative numbers break it:

```array
label: nums
values: 1 -1 1 1
pointers: lo=0 hi=1
highlight: 0 1
caption: k = 2: the sum is 0, so a window would grow
---
label: nums
values: 1 -1 1 1
pointers: lo=0 hi=3
highlight: 0..3
caption: 1 - 1 + 1 + 1 = 2: found one. Now shrink from the left
---
label: nums
values: 1 -1 1 1
pointers: lo=1 hi=3
highlight: 1..3
caption: the sum drops to 1 and the window can't grow: [1, 1] at 2..3 is missed
```

When the window sum is too small, growing might help or might not, and when it's too large,
shrinking might not help either. There's no rule for which end to move, so we need another idea.

## The key insight: a subarray sum is a difference of two prefix sums

Let `prefix[i]` be the sum of the first `i` elements, with `prefix[0] = 0` for the empty prefix.
Then `nums[j:i]` sums to `prefix[i] - prefix[j]`
([prefix sums](#/algo/learn/patterns/prefix-sums-and-products)). So

```
nums[j:i] sums to k   ⇔   prefix[j] == prefix[i] - k
```

For Example 1, `prefix = [0, 2, 3, 6, 5, 6]`, and each pair of prefixes that differ by 3 is one
subarray:

```array
label: prefix
values: 0 2 3 6 5 6
pointers: j=0 i=2
highlight: 0 2
caption: 3 - 0 = 3: nums[0:2] = [2, 1]
---
label: prefix
values: 0 2 3 6 5 6
pointers: j=2 i=3
highlight: 2 3
caption: 6 - 3 = 3: nums[2:3] = [3]
---
label: prefix
values: 0 2 3 6 5 6
pointers: j=1 i=4
highlight: 1 4
caption: 5 - 2 = 3: nums[1:4] = [1, 3, -1]
---
label: prefix
values: 0 2 3 6 5 6
pointers: j=2 i=5
highlight: 2 5
caption: 6 - 3 = 3: nums[2:5] = [3, -1, 1]
```

Now walk once. At each `i` we need **how many** earlier prefixes equal `prefix[i] - k`. A
[hash map](#/algo/learn/data-structures/hash-maps-and-sets) from prefix sum to the number of
times it has appeared answers that in O(1), and we only ever need the running total, not the
whole prefix array. The map through Example 1 (`k = 3`):

```array
label: seen
values: "0: 1"
indices: false
caption: the seed: the empty prefix, sum 0
---
label: seen
values: "0: 1" "2: 1" "3: 1"
indices: false
highlight: 0
caption: total 3 after [2, 1]: 3 - 3 = 0 is in seen once, so count = 1
---
label: seen
values: "0: 1" "2: 1" "3: 1" "6: 1" "5: 1"
indices: false
highlight: 1 2
caption: totals 6, then 5: they look up 3 and 2, one each, so count = 3
---
label: seen
values: "0: 1" "2: 1" "3: 1" "6: 2" "5: 1"
indices: false
highlight: 2
caption: total 6 again: 6 - 3 = 3 seen once, count = 4. Then 6's count goes to 2
```

## The solution

```solution
```

Why it's correct: each subarray `nums[j:i]` that sums to `k` is one earlier prefix `prefix[j]`
equal to `prefix[i] - k`. When the loop reaches `i`, `seen` holds exactly the prefixes
`prefix[0..i-1]` with their counts, so `seen[total - k]` counts every such subarray ending at
`i`, once. Summing over all `i` counts every subarray once.

What to watch for:

- **The seed `{0: 1}`** stands for the empty prefix. Without it, subarrays that start at index 0
  (like `[3]` in `[3, 4]`) are never counted.
- **Look up, then record.** Recording `total` first lets the current prefix pair with itself when
  `k == 0`, counting an empty subarray: `[5]` with `k = 0` would give 1 instead of 0.
- **Counts, not a set.** `[0, 0, 0]` with `k = 0` has the prefix 0 four times; a set would forget
  how many.

## Complexity

- **Time: O(n).** One pass, one O(1) average lookup and one update per element.
- **Space: O(n)** for the map: up to n + 1 distinct prefix sums.

The O(n) extra space is the price of the speed. If every number were positive, the sliding window
would solve it in O(n) time and O(1) space; say so if the interviewer changes the constraints.

## Pitfalls and variations

- **Scanning a list of earlier prefixes** (`prefix[:i].count(prefix[i] - k)`) has the right idea
  but costs O(n) per element: O(n²) again. The large hidden tests reject it.
- **Breaking out of the brute force once `total > k`.** Negative numbers can bring it back down.
- **Overflow.** Here running totals stay within ±2 × 10^7 and the answer fits in 32 bits. Larger
  inputs need 64-bit totals (and a 64-bit count: n = 10^5 zeros with `k = 0` give 5 × 10^9).
- **Longest subarray with sum k**: store the *first* index of each prefix sum instead of a count,
  as in [Contiguous Array](#/algo/problem/a102_contiguous_array).
- **Subarrays whose sum is divisible by k**: key the map by `total % k` (in Python `%` is never
  negative; in Java and C++ add `k` and take `% k` again). Two prefixes with the same remainder
  bracket a sum divisible by `k`.
- **Submatrices that sum to a target**: fix a pair of rows, collapse the columns between them into
  one array of column sums, and run this algorithm on it: O(rows² × cols).
- **Only one subarray needed** ("does any subarray sum to k?"): a set of prefixes is enough, and
  you can return at the first hit.
- This is the [hashing pattern](#/algo/learn/patterns/hashing) on top of prefix sums, the same
  combination as [Two Sum](#/algo/problem/a01_two_sum): look up the complement (`total - k`, like
  `target - x`) among what you've already seen.
