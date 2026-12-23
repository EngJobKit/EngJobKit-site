## Understand the problem

A permutation uses every element exactly once; only the order changes. Count them before writing
anything: the first place has `n` options, the second `n - 1`, down to one for the last, so there
are `n × (n - 1) × ... × 1 = n!` permutations.

| `len(nums)` | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Permutations | 1 | 2 | 6 | 24 | 120 | 720 |

Things to say out loud:

- **The output is n! lists of n numbers**, so no algorithm can do better than O(n · n!). The
  small limit on `n` says the same thing. The aim is to spend little more than that.
- **The elements are distinct**, so different arrangements are different answers. Ask about it:
  with repeated values the solution needs a change (see the end).
- **One element** has one permutation, `[[x]]`.

## Brute force: every sequence, then keep the ones without repeats

Fill each of the `n` places with any of the `n` values, which makes nⁿ sequences, and keep those
in which no value appears twice:

```python
from itertools import product


def permute(self, nums: list[int]) -> list[list[int]]:
    n = len(nums)
    return [list(seq) for seq in product(nums, repeat=n) if len(set(seq)) == n]
```

It's correct, but most of what it builds is thrown away, and the share grows quickly:

| `n` | Permutations | Sequences built |
|---|---|---|
| 3 | 6 | 27 |
| 6 | 720 | 46,656 |
| 8 | 40,320 | 16,777,216 |
| 10 | 3,628,800 | 10,000,000,000 |

A sequence like `[5, 5, ...]` is doomed from its second place on, yet the brute force finishes it
anyway. The fix is to never put a used value in a place at all.

## The key insight: choose only from the unused elements

Build the permutation one place at a time, and at each place offer only the elements that aren't
in it yet. Every path through the choices is then a permutation, and nothing is thrown away. The
tree for `[5, -2, 8]`, with only the branch that starts with 5 drawn in full:

```mermaid
flowchart TD
  R["[ ]"] -->|5| A["[5]"]
  R -->|-2| B["[-2]<br/>2 below"]:::muted
  R -->|8| C["[8]<br/>2 below"]:::muted
  A -->|-2| AB["[5, -2]"]
  A -->|8| AC["[5, 8]"]
  AB -->|8| ABC["[5, -2, 8]"]:::good
  AC -->|-2| ACB["[5, 8, -2]"]:::good
```

The answers are the leaves, in green: a path is recorded only when it holds all `n` elements.

How does a call know what is unused? Not with a `start` index, as in
[Subsets](#/algo/problem/a46_subsets): after choosing 8, the 5 and the -2 to its **left** must
still be offered. Instead keep a list of flags, `used`, beside the `path`. Choosing sets a flag;
un-choosing clears it again, so that the element is free for the next branch. Here are the flags
(highlighted cells) as the search walks from `[5, 8, -2]` to the next branch:

```array
label: nums
values: 5 -2 8
highlight: 0
caption: path = [5]: -2 and 8 are free
---
label: nums
values: 5 -2 8
highlight: 0 2
caption: path = [5, 8]: only -2 is free
---
label: nums
values: 5 -2 8
highlight: 0 1 2
caption: path = [5, 8, -2]: nothing is free, so record it
---
label: nums
values: 5 -2 8
highlight: 1
caption: pop -2, 8 and 5, then choose -2: the 5 on its left is free again
```

This is [backtracking](#/algo/learn/patterns/backtracking): choose, explore, un-choose. The
un-choose step now has two parts, the `pop` and clearing the flag, and forgetting either one
leaks a choice from one branch into the next.

## The solution

```solution
```

**Why it's correct.** Take any permutation. At each place the element it needs is not yet used,
so the loop offers it, and the search follows that permutation down to a leaf: nothing is
missing. Two different paths differ in the element they put in some place, so they are
different permutations: nothing is repeated.

**Swapping in place instead.** A second classic way keeps no `used` list. Place `i` is filled by
swapping each of the elements from `i` on into position `i`, recursing on `i + 1`, and swapping
back. The elements before `i` are the chosen ones and those from `i` on are the free ones, so the
array itself plays the role of `used`:

```python
def permute(self, nums: list[int]) -> list[list[int]]:
    nums = nums[:]  # work on a copy, not the caller's list
    out = []

    def place(i):
        if i == len(nums):
            out.append(nums[:])
            return
        for j in range(i, len(nums)):
            nums[i], nums[j] = nums[j], nums[i]  # bring nums[j] into place i
            place(i + 1)
            nums[i], nums[j] = nums[j], nums[i]  # and put it back

    place(0)
    return out
```

Either is a good answer. The `used` version is easier to get right under pressure and it extends
to repeated values; the swap version is shorter and needs no extra list.

## Complexity

- **Time: O(n · n!).** The tree has n! leaves, and each one copies a path of `n` numbers into
  the output. The calls above the leaves add up to fewer than 2 × n! for any `n` (1,237 of them
  for `n = 6`, against 720 leaves), and each loops over the `n` elements, so the total stays
  O(n · n!).
- **Space: O(n)** besides the output: `path`, `used` and a call stack `n` deep. The output itself
  takes O(n · n!).

The tests can't time this problem: with at most 6 numbers even the nⁿ brute force finishes
quickly. The interviewer still expects the backtracking search, and the table above is the
reason to give.

## Pitfalls and variations

- **Forgetting to clear `used[i]`** after the recursive call. The first branch then keeps its
  elements locked, and only `[5, -2, 8]` is found.
- **Storing `path` instead of a copy.** Every entry is the same list, empty at the end.
- **Checking `x in path` instead of a flag** works for distinct values, at O(n) a check. It
  breaks as soon as values repeat, because it looks at values and not positions.
- **Using a `start` index** gives combinations, in one order each: `[[5, -2, 8]]`.
- **Follow-up: `nums` has repeated values.** Sort it, and skip `nums[i]` when it equals
  `nums[i - 1]` and `used[i - 1]` is false. Copies of a value are then always taken left to right,
  so each distinct arrangement is built once. The same idea, "one copy of a value per place",
  appears in [Subsets II](#/algo/problem/a206_subsets_ii) and
  [Combination Sum II](#/algo/problem/a204_combination_sum_ii).
- **Follow-up: only the next permutation in sorted order, in place.** From the right, find the
  first element smaller than the one after it, swap it with the smallest larger element to its
  right, and reverse the rest: O(n), no listing.
- **Follow-up: the k-th permutation in sorted order.** Each choice of the first element covers
  (n - 1)! permutations, so `k // (n - 1)!` picks it, and so on down: O(n²) without generating
  the others.
- **Follow-up: arrangements of `k` of the `n` elements.** Record when the path has `k` elements.
  There are n! / (n - k)! of them.
