## Understand the problem

With repeated values, a subset is no longer "which elements": it is **how many copies of each
value**. Two selections that take the first 5 and the second 5 respectively are the same subset
`[5]`.

That view also counts the answers. A value with `c` copies can be taken 0, 1, ..., `c` times, so
the number of distinct subsets is the product of `(c + 1)` over the distinct values:

| `nums` | Copies of each value | Distinct subsets | Selections of elements |
|---|---|---|---|
| `[6, 0]` | 1 and 1 | 2 × 2 = 4 | 4 |
| `[5, 1, 5]` | one 1, two 5s | 2 × 3 = 6 | 8 |
| `[-3, -3, -3]` | three -3s | 4 | 8 |
| 24 copies of 8 | 24 | 25 | 16,777,216 |
| twelve 7s and twelve -7s | 12 and 12 | 13 × 13 = 169 | 16,777,216 |

The last column is 2ⁿ, the number of ways to choose elements. When many values repeat it is far
bigger than the answer, and that gap is what this problem is about.

Things to say out loud:

- **The empty subset is always there**, and so is the whole list.
- **With no repeats** this is exactly [Subsets](#/algo/problem/a46_subsets), and the answer has
  2ⁿ entries. The limit of 2,500 subsets means the long inputs must be full of repeats.
- **The order inside a subset doesn't matter**, so `[1, 5]` and `[5, 1]` are one subset.

## Brute force: every selection, then remove the repeats

Generate all 2ⁿ selections, sort each one so that equal subsets look the same, and keep them in a
set. Sorting `nums` first does the sorting once:

```python
from itertools import combinations


def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    found = {c for size in range(len(nums) + 1) for c in combinations(nums, size)}
    return [list(c) for c in found]
```

It's correct and short. But it always does 2ⁿ work, however few distinct subsets there are: for
24 copies of one value it builds 16.8 million tuples to return 25 lists. The tests include inputs
like that, and this version runs out of time on them.

## The key insight: one copy of each value per place

Run the Subsets search on `[5, 1, 5]`, sorted to `[1, 5, 5]`, and see where the repeats come from.
The first place of the subset can hold the 1, the first 5 or the second 5. Starting with the
first 5 or the second 5 leads to exactly the same searches below, except that the second 5 has
fewer elements left after it. So the second 5 can only repeat subsets the first 5 already found.

The rule is: **in one place, try each value once**, with its first available copy. Sorted, the
copies of a value are side by side, so a repeat is one comparison with the element before it:

```python
if i > start and nums[i] == nums[i - 1]:
    continue  # this value was the previous option for this same place
```

```array
label: nums
values: 1 5 5
pointers: start=0 i=2
highlight: 2
caption: first place, path = []: i > start and 5 equals the 5 before it. Skip
---
label: nums
values: 1 5 5
pointers: start=2
highlight: 1 2
caption: second place, path = [5]: i = start = 2, the first option. Take it: [5, 5]
```

The test is `i > start`, not `i > 0`. A copy that is the **first** option for its place is a new
choice, even if it repeats the value just taken; that is how `[5, 5]` is built.

Here is the whole search. Every node is an answer, as in Subsets, and the grey edges are the
skipped options:

```mermaid
flowchart TD
  R["[ ]<br/>start = 0"] -->|1| A["[1]<br/>start = 1"]
  R -->|5| B["[5]<br/>start = 2"]
  R -.->|second 5| S1["skipped"]:::muted
  A -->|5| AB["[1, 5]<br/>start = 2"]
  A -.->|second 5| S2["skipped"]:::muted
  AB -->|5| ABB["[1, 5, 5]<br/>start = 3"]
  B -->|5| BB["[5, 5]<br/>start = 3"]
```

Six calls, six subsets, and no set to clean up after them.

There is a second way to see the same search: for each distinct value, decide **how many**
copies to take. It turns the "double the list" version of Subsets into "multiply the list":

```python
from collections import Counter


def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
    out = [[]]
    for value, count in Counter(nums).items():
        out = [s + [value] * k for s in out for k in range(count + 1)]
    return out
```

Both are fine in an interview. The backtracking version is the one to know, because the same
skip line fixes [Combination Sum II](#/algo/problem/a204_combination_sum_ii) and the other "the
input has duplicates" variants.

## The solution

```solution
```

**Why it's correct.** Nothing is missing: write any subset in sorted order and, for each value,
take its leftmost copies. Each choice is then either the copy at `start` or the first copy of its
value after `start`, and the skip lets both through. Nothing is repeated: the values tried in one
loop are all different, so two different paths put different values in some place, and two
sorted lists that differ in some place are different subsets.

## Complexity

Let `n = len(nums)` and `S` be the number of distinct subsets (the size of the answer).

- **Time: O(n · S)**, plus O(n log n) for the sort. There is one call per distinct subset; each
  call copies a path of at most `n` numbers, and its loop, skipped copies included, runs over at
  most `n` elements. With no repeats `S = 2ⁿ` and this is the O(n · 2ⁿ) of Subsets. With 24
  copies of one value it is 25 calls, against the brute force's 16.8 million selections.
- **Space: O(n)** for `path` and the call stack, besides the output.

## Pitfalls and variations

- **Forgetting to sort.** The skip compares neighbors, so copies must be adjacent. Unsorted,
  `[5, 1, 5]` returns `[5]` twice, and `[5, 1]` beside `[1, 5]`.
- **`i > 0` instead of `i > start`.** A value can then never be taken twice: Example 2 returns
  only `[[], [-3]]`.
- **Deduplicating with a set** instead of the skip. Fine for 10 numbers, too slow for 24 copies
  of one value, and an interviewer will ask how to avoid building the repeats.
- **Storing `path` instead of a copy**, or forgetting the `pop`: see
  [backtracking](#/algo/learn/patterns/backtracking).
- **Follow-up: how many distinct subsets?** No listing needed: multiply `count + 1` over the
  distinct values, O(n) with a hash map.
- **Follow-up: distinct subsets with a given sum.** Record only when the remaining sum is 0, and
  stop the loop at a value that is too big. That is
  [Combination Sum II](#/algo/problem/a204_combination_sum_ii).
- **Follow-up: distinct permutations of a list with repeats.** Order matters there, so there is
  no `start`; the skip becomes "`nums[i] == nums[i - 1]` and `nums[i - 1]` is not in use" (see
  [Permutations](#/algo/problem/a205_permutations)).
