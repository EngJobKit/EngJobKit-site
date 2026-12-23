## Understand the problem

We want the longest stretch of the array where the 0s and 1s are tied. Only counts matter, not
their order inside the stretch: `[1, 1, 0, 0]` and `[0, 1, 0, 1]` are both balanced. A balanced
subarray always has even length, and the answer is 0 when nothing balances.

- `[0, 1]` → 2, and `[0, 0]` → 0.
- `[1, 0, 0, 1, 1, 0]` → 6: the whole array.
- `[0, 0, 1, 1, 1]` → 4: the longest one starts at index 0, an edge case for the method below.
- `[1, 1, 1]` → 0.

## Brute force: try every start

For each start `i`, extend the end `j` one step at a time, counting 0s and 1s, and record the
length whenever the counts are equal:

```python
best = 0
for i in range(len(nums)):
    ones = zeros = 0
    for j in range(i, len(nums)):
        if nums[j] == 1:
            ones += 1
        else:
            zeros += 1
        if ones == zeros:
            best = max(best, j - i + 1)
return best
```

**O(n²) time**, O(1) space: 5 × 10^9 steps for n = 10^5. A
[sliding window](#/algo/learn/patterns/sliding-window) can't fix it: a window can go from balanced
to unbalanced and back as it grows, so there's no rule for when to move its left end.

## The key insight: equal balances bracket a balanced subarray

Count each 1 as +1 and each 0 as -1. Then "as many 0s as 1s" becomes "sums to 0". Keep a running
sum, the **balance**: the number of 1s minus the number of 0s so far. The sum of
`nums[j+1..i]` is `balance[i] - balance[j]`, so that subarray is balanced exactly when
`balance[i] == balance[j]`. This is [prefix sums](#/algo/learn/patterns/prefix-sums-and-products)
with a twist: we're looking for two equal prefix values, as far apart as possible.

The balance before any element is 0. Writing it at index -1 lets subarrays that start at index 0
be found the same way as the rest. For `[0, 1, 1, 0, 0, 0, 1]`:

```grid
collabels: -1 0 1 2 3 4 5 6
rowlabels: nums balance
_ 0 1 1 0 0 0 1
0 -1 0 1 0 -1 -2 -1
highlight: 1,1 1,7
caption: balance -1 after index 0 and again after index 6: nums[1..6] is balanced
```

The balance is -1 after index 0 and after index 6, so `nums[1..6] = [1, 1, 0, 0, 0, 1]` sums to 0:
three of each, length 6. The balance 0 at index -1 and index 3 gives `nums[0..3]`, length 4.

For each index `i`, the longest balanced subarray ending at `i` starts right after the **first**
index with the same balance. So one pass with a
[hash map](#/algo/learn/data-structures/hash-maps-and-sets) from balance to the first index where
it appeared does the job:

| i | nums[i] | balance | seen before? | length | best |
|---|---|---|---|---|---|
| -1 | | 0 | (the seed) | | 0 |
| 0 | 0 | -1 | no: store -1 → 0 | | 0 |
| 1 | 1 | 0 | at -1 | 1 - (-1) = 2 | 2 |
| 2 | 1 | 1 | no: store 1 → 2 | | 2 |
| 3 | 0 | 0 | at -1 | 3 - (-1) = 4 | 4 |
| 4 | 0 | -1 | at 0 | 4 - 0 = 4 | 4 |
| 5 | 0 | -2 | no: store -2 → 5 | | 4 |
| 6 | 1 | -1 | at 0 | 6 - 0 = 6 | 6 |

The map's contents as the pass goes:

```array
label: first_seen
values: "0: -1"
indices: false
caption: the seed: balance 0 before the array
---
label: first_seen
values: "0: -1" "-1: 0" "1: 2"
indices: false
caption: after index 3: balance 0 came back twice, and its entry stayed at -1
---
label: first_seen
values: "0: -1" "-1: 0" "1: 2" "-2: 5"
indices: false
highlight: 1
caption: at index 6 the balance is -1 again: first seen at 0, so length 6
```

## The solution

```solution
```

Why it's correct: every balanced subarray `nums[j+1..i]` has `balance[j] == balance[i]`, with
`j = -1` for a subarray starting at 0. When the loop reaches `i`, `first_seen[balance]` is the
smallest such `j`, so `i - first_seen[balance]` is the longest balanced subarray ending at `i`.
The answer is the best of these over all `i`.

What to watch for:

- **The seed `{0: -1}`.** Without it, a balanced subarray that starts at index 0, such as all of
  `[1, 0, 0, 1, 1, 0]`, is missed.
- **Keep the first index, never the latest.** Overwriting the entry each time makes the next match
  measure from a later start, which gives a shorter subarray.
- **Check before storing.** If the balance is new, store it; if it was seen, measure. Doing both
  for a seen balance is the overwrite bug above.

## Complexity

- **Time: O(n).** One pass, with one O(1) average hash-map lookup or insert per element.
- **Space: O(n).** The balance stays within -n..n, so the map holds at most n + 1 entries. The Java
  and C++ solutions use that bound: an array of 2n + 1 slots indexed by `balance + n`, which is
  the same table without hashing.

## Pitfalls and variations

- **Looking up the last index with the same balance by scanning a list** (`balances.index(b)`)
  instead of a hash map makes it O(n²) again. The large hidden tests reject it.
- **Keying the map by the pair (zeros, ones).** Two prefixes bracket a balanced subarray when
  their *difference* `ones - zeros` matches, not when the counts themselves do: the counts only
  ever grow, so no pair repeats.
- **Counting balanced subarrays** instead of the longest: store how many times each balance has
  appeared and add that count at each step. That's
  [Subarray Sum Equals K](#/algo/problem/a103_subarray_sum_equals_k) with k = 0.
- **The longest subarray with sum k**, any integers: the same first-seen map, looking up
  `balance - k`.
- **Three symbols** (equal numbers of 0s, 1s and 2s): key the map by the pair
  `(ones - zeros, twos - zeros)`. Two prefixes with the same pair bracket a subarray with equal
  counts of all three.
- **More 1s than 0s** (the longest subarray with a positive sum, as in "longest well-performing
  interval"): if the balance at `i` is positive, the whole prefix qualifies. Otherwise look up the
  first index of `balance - 1` in the same first-seen map. The balance moves by exactly 1 per step,
  so it reaches `balance - 1` before any lower value, and that first index is the earliest start.
- This is the [hashing pattern](#/algo/learn/patterns/hashing): decide what the map is keyed by
  (the balance) and what it stores (the first index), then answer each question with one lookup.
