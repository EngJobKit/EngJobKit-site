## Understand the problem

We need three values in index order, each strictly larger than the one before. They may be far
apart, and anything may sit between them.

| `nums` | Answer | Why |
|---|---|---|
| `[5, 1, 6, 2, 7]` | True | 1 < 2 < 7 (also 5 < 6 < 7) |
| `[3, 4, 1, 2]` | False | two increasing pairs, nothing after either is larger |
| `[4, 5, 1, 0, 6]` | True | 4 < 5 < 6; the 1 and 0 in between don't matter |
| `[2, 2, 2]` | False | equal values aren't increasing |
| `[1, 2]` | False | fewer than three values |

This is the longest increasing subsequence question with the length fixed at 3, and that's what
makes an O(1)-space answer possible.

## Brute force

Three nested loops try every triple of indices: **O(n³)**. Better, try each index `j` as the
middle. It works when something on its left is smaller and something on its right is larger:

```python
for j in range(1, len(nums) - 1):
    if min(nums[:j]) < nums[j] < max(nums[j + 1 :]):
        return True
return False
```

`min` and `max` each scan their slice, so this is **O(n²)**. On 20,000 values with no triple
that's 400 million element visits, several seconds of Python.

## Better: precompute both sides

The slices are recomputed from scratch at every `j`, but `min(nums[:j])` is just
`min(nums[:j - 1])` with one more value. Two passes build both sides as arrays, the
[prefix](#/algo/learn/patterns/prefix-sums-and-products) idea with `min` and `max` in place of
sums: `left_min[j]` (smallest before `j`) from the left, and `right_max[j]` (largest after `j`)
from the right. Then one more pass checks each middle in O(1). For Example 1:

```grid
collabels: 0 1 2 3 4
rowlabels: nums left_min right_max
5 1 6 2 7
_ 5 1 1 1
7 7 7 7 _
highlight: 0,2 1,2 2,2 0,3 1,3 2,3
caption: j = 2: 1 < 6 < 7, a triple (j = 3 works too: 1 < 2 < 7)
```

That's **O(n)** time and O(n) space. The follow-up asks for O(1) space.

## The key insight: keep the best first value and the best second value

Scanning left to right, what about the past matters for finishing a triple? Only the **smallest
value that ends an increasing pair** so far: any later value above it completes a triple. Call it
`second`. To keep `second` up to date we also need `first`, the smallest value so far, because a
new value above `first` ends a pair. Two numbers, updated in one pass: the
[running state](#/algo/learn/patterns/running-state-in-one-pass) pattern.

For each value `x`:

- `x <= first`: a new smallest value. It can't end a pair (nothing before it is smaller).
- `first < x <= second`: `x` ends a pair, with a lower end than `second`. Keep it.
- `x > second`: `second` ends a pair, so something before it is smaller. Triple found.

Walking Example 3, `[4, 5, 1, 0, 6]`:

```array
label: nums
values: 4 5 1 0 6
pointers: first=0
caption: 4: first = 4
---
label: nums
values: 4 5 1 0 6
pointers: first=0 second=1
highlight: 0 1
caption: 5 > first: second = 5, the pair 4 < 5
---
label: nums
values: 4 5 1 0 6
pointers: first=2 second=1
caption: 1 <= first: first = 1. It now sits after second, and that's fine
---
label: nums
values: 4 5 1 0 6
pointers: first=3 second=1
caption: 0 <= first: first = 0
---
label: nums
values: 4 5 1 0 6
pointers: first=3 second=1 x=4
highlight: 0 1 4
caption: 6 > second = 5: the 4 before the 5 makes 4 < 5 < 6. True
```

The third frame is the part that worries people. After `first` drops to 1, the two variables
are out of index order and no longer form a pair. But `second = 5` still means "some value
before the 5 was smaller" (the 4), and that's all a triple needs. The new `first` is there for
the future: if a 2 came next, it would replace `second` with a lower pair end, 1 < 2.

```mermaid
flowchart TD
  X["next value x"] --> A{"x <= first?"}
  A -- yes --> F["first = x"]
  A -- no --> B{"x <= second?"}
  B -- yes --> S["second = x"]
  B -- no --> T["return True"]:::good
  F --> X
  S --> X
```

## The solution

```solution
```

**Why it works.** After each value, `first` is the smallest value so far and `second` is the
smallest value that has a smaller value before it. Both cases keep that true: a value at or
below `first` has nothing smaller before it, so it can't change `second`. Returning `True` is
always right, because `x > second` and something before `second` is smaller. And if a triple
`a < b < c` exists, `b` ends a pair, so by the time we reach `c`, `second <= b < c`: the scan
returns `True` at `c` or earlier.

Start both at infinity (`Integer.MAX_VALUE` in Java, `INT_MAX` in C++). A real maximum value in
the input is harmless, because `x <= second` catches it.

## Complexity

- **Time: O(n).** One pass, constant work per value, stopping at the first triple.
- **Space: O(1).** Two numbers.

| Approach | Time | Extra space |
|---|---|---|
| Every triple | O(n³) | O(1) |
| Each middle, `min`/`max` of the slices | O(n²) | O(n) for the slices |
| `left_min` and `right_max` arrays | O(n) | O(n) |
| `first` and `second` | O(n) | O(1) |

## Pitfalls and variations

- **`<` instead of `<=`.** With `if x < first` and `elif x < second`, the input `[1, 1, 1]` sets
  `first = 1`, then `second = 1` (because `1 < first` fails), and at the third 1 both tests fail,
  so it returns `True`: equal values counted as increasing.
- **Treating `first` and `second` as the answer.** After `[4, 5, 1]` they are 1 and 5, which are
  not a pair in index order. To return indices, also store, whenever `second` is set, the index of
  the `first` value at that moment.
- **Starting from `nums[0]`** without checking the length fails on an empty or one-value input.
- **Increasing subsequence of length k:** keep k - 1 values, where `tails[i]` is the smallest end
  of an increasing subsequence of length i + 1, and put each `x` at the first tail that is `>= x`.
  That's O(n · k), or O(n log k) with a binary search, and with no fixed k it's exactly the
  patience-sorting solution to
  [Longest Increasing Subsequence](#/algo/problem/a06_longest_increasing_subsequence).
- **Count the triples** instead: for each middle, multiply how many smaller values lie to its left
  by how many larger lie to its right. That needs counts, not just a min and a max, and takes a
  Fenwick tree or O(n²).
