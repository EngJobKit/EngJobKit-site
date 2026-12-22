## Understand the problem

Take any selection of the numbers, including none of them and all of them. Order doesn't matter:
`[3, 8]` and `[8, 3]` are one subset, so only one of them may be returned.

It helps to know how many answers there are before writing anything. Each number is either in or
out, and the decisions are independent, so `n` numbers have 2 × 2 × ... × 2 = **2ⁿ** subsets.

| `nums` | Subsets | How many |
|---|---|---|
| `[]` | `[]` | 1 |
| `[-4]` | `[]`, `[-4]` | 2 |
| `[3, 8]` | `[]`, `[3]`, `[8]`, `[3, 8]` | 4 |
| `[3, 8, 5]` | the 4 above, and each of them with a 5 | 8 |
| 12 numbers | | 4,096 |

Things to say out loud:

- **An empty input has one subset**, the empty one: the answer is `[[]]`, not `[]`.
- **The output is exponential**, so no algorithm can beat 2ⁿ. The constraint of 12 numbers says
  the same thing. The aim is to spend little more than the size of the output.
- **The numbers are distinct**, so different selections are always different subsets. Ask about
  this one: with duplicates the solution needs a change (see the end).

## Brute force: pick any unused number, then remove the repeats

Grow a selection one number at a time. At each step try every number that isn't in it yet, and
use a set to drop the selections that turn out to be the same:

```python
def subsets(self, nums: list[int]) -> list[list[int]]:
    found = set()
    path = []

    def build():
        found.add(tuple(sorted(path)))  # the same subset in any order gives the same key
        for x in nums:
            if x not in path:
                path.append(x)
                build()
                path.pop()

    build()
    return [list(s) for s in found]
```

It's correct, but it builds every **ordering** of every subset. `[3, 8, 5]` is reached in six
ways, and a subset of all 12 numbers in 12! ways:

| Numbers | Subsets | Ordered selections built |
|---|---|---|
| 3 | 8 | 16 |
| 10 | 1,024 | 9,864,101 |
| 12 | 4,096 | 1,302,061,345 |

The set hides the repeats from the answer. It doesn't avoid the work of building them.

## The key insight: only choose to the right

To build each subset once, fix one order in which it may be built. The natural one is the order
of `nums`: after choosing `nums[i]`, only the numbers **after** index `i` may be chosen. Then
`[3, 8]` can be built (8 comes after 3) and `[8, 3]` can't (3 isn't after 8).

```array
label: nums
values: 3 8 5
pointers: start=0
caption: path = []: any of the three may come next
---
label: nums
values: 3 8 5
pointers: start=1
highlight: 0
caption: path = [3]: 8 or 5 may come next
---
label: nums
values: 3 8 5
pointers: start=2
highlight: 1
dim: 0
caption: path = [8]: only 5. The 3 is behind us: [3, 8] is built from [3]
```

One number, `start`, carries the whole rule: it is the first index that may still be chosen. The
recursion walks this tree, top to bottom and left to right:

```mermaid
flowchart TD
  R["[ ]<br/>start = 0"] -->|3| A["[3]<br/>start = 1"]
  R -->|8| B["[8]<br/>start = 2"]
  R -->|5| C["[5]<br/>start = 3"]
  A -->|8| AB["[3, 8]<br/>start = 2"]
  A -->|5| AC["[3, 5]<br/>start = 3"]
  AB -->|5| ABC["[3, 8, 5]<br/>start = 3"]
  B -->|5| BC["[8, 5]<br/>start = 3"]
```

**Every node is an answer**, not only the leaves: eight nodes, eight subsets. So each call
records the current selection before it tries to extend it.

This is [backtracking](#/algo/learn/patterns/backtracking): choose, explore, un-choose. The
selection lives in a single list, `path`, that grows on the way down the tree and shrinks on the
way back up. Here is the walk from `[3]` to `[8]`:

```array
label: path
values: 3 _ _
indices: false
caption: record [3]
---
label: path
values: 3 8 _
indices: false
highlight: 1
caption: choose 8, record [3, 8]
---
label: path
values: 3 8 5
indices: false
highlight: 2
caption: choose 5, record [3, 8, 5]
---
label: path
values: 3 5 _
indices: false
highlight: 1
caption: pop 5 and 8, choose 5, record [3, 5]
---
label: path
values: 8 _ _
indices: false
highlight: 0
caption: pop 5 and 3, choose 8, record [8]
```

## The solution

```solution
```

**Why it's correct.** Write any subset in the order of `nums`. Its indices go up, so the calls
can choose them one after another, and that subset is recorded: nothing is missing. And since
the indices always go up along a path, that is the only way to reach it: nothing is repeated.

## Other ways to get the same list

These are worth knowing, because each one is the better starting point for some follow-up.

**Take it or leave it.** Decide each number in turn: leave it out, or put it in. The subsets are
now the leaves of the tree, reached after `n` decisions, so record only at the end. This is the
shape that turns into the 0/1 knapsack in
[dynamic programming](#/algo/learn/dynamic-programming/knapsack-and-coin-problems).

```python
def decide(i):
    if i == len(nums):
        out.append(path[:])
        return
    decide(i + 1)  # leave nums[i] out
    path.append(nums[i])
    decide(i + 1)  # put nums[i] in
    path.pop()
```

**Double the list.** Start with `[[]]`. For each number, copy every subset found so far with the
number added. There's no recursion at all:

```python
def subsets(self, nums: list[int]) -> list[list[int]]:
    out = [[]]
    for x in nums:
        out += [subset + [x] for subset in out]
    return out
```

```grid
rowlabels: start "add 3" "add 8" "add 5"
[] _ _ _ _ _ _ _
[] 3 _ _ _ _ _ _
[] 3 8 38 _ _ _ _
[] 3 8 38 5 35 85 385
highlight: 1,1 2,2 2,3 3,4 3,5 3,6 3,7
caption: each step doubles the list (38 stands for [3, 8])
```

**Count in binary.** The numbers 0 to 2ⁿ - 1 are all the patterns of `n` bits, and bit `i` says
whether `nums[i]` is in. See [bitmasks as sets](#/algo/learn/data-structures/bitmasks-as-sets).

```python
def subsets(self, nums: list[int]) -> list[list[int]]:
    n = len(nums)
    return [[nums[i] for i in range(n) if mask >> i & 1] for mask in range(1 << n)]
```

In an interview, write the backtracking version unless asked otherwise. The same loop, with small
changes, solves combinations, combination sum and the versions with duplicates.

## Complexity

- **Time: O(n · 2ⁿ).** There are 2ⁿ calls, one per subset, and each copies a path of up to `n`
  numbers. The copying is not wasted: the output itself holds n · 2ⁿ⁻¹ numbers, because each
  number is in half of the subsets.
- **Space: O(n)** besides the output: `path` and the call stack are at most `n` deep. The output
  takes O(n · 2ⁿ).

For 12 numbers that is 4,096 calls, about 300,000 times fewer than the brute force.

## Pitfalls and variations

- **Storing `path` instead of a copy.** `out.append(path)` adds the same list 2ⁿ times, and by
  the end it is empty: the result is `[[], [], [], ...]`.
- **Recursing with `start + 1` instead of `i + 1`.** The next choice is then allowed to come from
  before `i`, or to be `i` again: for `[3, 8, 5]` it produces `[5, 8]` and even `[5, 5]`.
- **Forgetting the `pop`.** Numbers from one branch stay in the path of the next.
- **Recording only at the leaves** of this tree. That loses `[]`, `[3]`, `[8]` and `[3, 8]`.
- **Follow-up: `nums` has duplicates.** Sort it, and in the loop skip `nums[i]` when `i > start`
  and `nums[i] == nums[i - 1]`: at one position, each value is tried once.
- **Follow-up: only subsets of size `k`.** Record when `len(path) == k` and return. Stop the loop
  early when too few numbers are left to reach `k`.
- **Follow-up: subsets with a given sum.** Pass the remaining sum down and cut branches that
  overshoot. [Combination Sum](#/algo/problem/a47_combination_sum) does this, with each number
  allowed more than once.
- **"How many subsets..." instead of "which"** is usually a counting problem: with only the
  remaining sum and the index as state, a memo replaces the listing.
