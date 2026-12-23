## Understand the problem

We want the subsets of `[1, 2, ..., n]` with exactly `k` elements. Their number is the binomial
coefficient C(n, k) = n! / (k! · (n - k)!), "n choose k":

| `n` | `k` | Combinations | All subsets (2ⁿ) |
|---|---|---|---|
| 4 | 3 | 4 | 16 |
| 5 | 1 | 5 | 32 |
| 20 | 10 | 184,756 | 1,048,576 |
| 24 | 22 | 276 | 16,777,216 |
| 24 | 24 | 1 | 16,777,216 |

Things to say out loud:

- **C(n, k) = C(n, n - k).** Choosing `k` numbers to keep is choosing `n - k` to leave out
  (Example 1), so `k = n` has one answer and `k = n - 1` has `n`.
- **The order inside a combination doesn't matter**, so each one should be built in one order
  only, increasing.
- **When `k` is close to `n`, the answer is tiny while 2ⁿ is not.** That gap is what the tests
  probe: they include `n = 24` with `k` near 24.

## Brute force: every subset, then keep those of size k

Count from 0 to 2ⁿ - 1, read each number's bits as a subset, and keep the subsets with `k` bits:

```python
def combine(self, n: int, k: int) -> list[list[int]]:
    return [
        [i + 1 for i in range(n) if mask >> i & 1]
        for mask in range(1 << n)
        if mask.bit_count() == k
    ]
```

It's correct, and it always costs 2ⁿ: about 16.8 million masks for `n = 24`, however few
combinations there are.

## The key insight: build in increasing order, and stop at size k

Use the search from [Subsets](#/algo/problem/a46_subsets). A call gets `start`, the smallest
number it may still choose; after choosing `x` it recurses with `x + 1`, so every combination is
built in increasing order and only once. Two changes for this problem: record the path only when
it holds `k` numbers, and **return** at that point, because a longer path can't be an answer.

That is already much better than the brute force for small `k`. It is not enough when `k` is
close to `n`. For `n = 24` and `k = 24` there is one answer, but the search still tries every
path that skips some number, and each of them dies only when it runs out of numbers: 16.8
million calls to find `[1, ..., 24]`.

## Pruning: leave room for the numbers still needed

When the path still needs `need` numbers, the next one, `x`, is followed by `need - 1` more,
each bigger than `x` and at most `n`. So `x` can be at most `n - need + 1`. Anything larger
leaves too few numbers, and the loop doesn't try it. This is
[pruning](#/algo/learn/patterns/pruning): skip a branch as soon as it can't succeed.

For `n = 4`, `k = 3` (highlighted cells are the values the loop may try):

```array
label: 1..n
values: 1 2 3 4
indices: false
highlight: 0 1
dim: 2 3
caption: path = [], need 3: the first number is at most 4 - 3 + 1 = 2
---
label: 1..n
values: 1 2 3 4
indices: false
highlight: 1 2
dim: 0 3
caption: path = [1], need 2: the next is from 2 to 4 - 2 + 1 = 3
---
label: 1..n
values: 1 2 3 4
indices: false
highlight: 2 3
dim: 0 1
caption: path = [1, 2], need 1: 3 or 4
```

The whole search. The grey edge is the cut branch; `[1, 4]` and `[2, 4]` are cut the same way,
one level down:

```mermaid
flowchart TD
  R["[ ]<br/>need 3"] -->|1| A["[1]<br/>need 2"]
  R -->|2| B["[2]<br/>need 2"]
  R -.->|3 or 4| X["cut: fewer than<br/>3 numbers left"]:::muted
  A -->|2| AB["[1, 2]<br/>need 1"]
  A -->|3| AC["[1, 3]<br/>need 1"]
  B -->|3| BC["[2, 3]<br/>need 1"]
  AB -->|3| ABC["[1, 2, 3]"]:::good
  AB -->|4| ABD["[1, 2, 4]"]:::good
  AC -->|4| ACD["[1, 3, 4]"]:::good
  BC -->|4| BCD["[2, 3, 4]"]:::good
```

With the bound, **every call is on the way to at least one answer**: there are no dead ends left
to explore. The difference shows when `k` is close to `n`:

| `n` | `k` | Combinations | Calls without the bound | Calls with it |
|---|---|---|---|---|
| 24 | 2 | 276 | 301 | 300 |
| 24 | 22 | 276 | 16,777,191 | 2,300 |
| 24 | 24 | 1 | 16,777,216 | 25 |

## The solution

```solution
```

**Why it's correct.** Every combination, written in increasing order, is built: each of its
numbers is at least `start` (it is bigger than the one before) and at most `n - need + 1` (the
numbers after it are bigger still and at most `n`), so the loop offers it. Each one is built
once, because the numbers along a path always increase and a set has only one increasing order.

## Complexity

- **Time: O(k · C(n, k)).** With the bound, every call is a prefix of some combination, and a
  combination has `k + 1` prefixes, so there are at most (k + 1) · C(n, k) calls. Each recorded
  path is copied in O(k). That is the size of the output, so it can't be beaten.
- **Space: O(k)** for the path and the call stack, besides the output.

## Pitfalls and variations

- **An off-by-one in the bound.** `range(start, n - need + 1)` stops one short: for Example 1 the
  first number can then only be 1, and `[2, 3, 4]` is lost.
- **Recursing with `start + 1` instead of `x + 1`.** The next number may then equal or precede
  the last one: `[2, 2]` and `[3, 2]` appear.
- **Forgetting the `return` after recording.** Without the bound it only wastes time. With the
  bound, `need` drops to 0 and below, the loop's upper end keeps growing, and the recursion never
  stops.
- **Storing `path` instead of a copy**: see [backtracking](#/algo/learn/patterns/backtracking).
- **Follow-up: count them.** C(n, k) from Pascal's rule, C(n, k) = C(n - 1, k - 1) + C(n - 1, k):
  a small [bottom-up table](#/algo/learn/dynamic-programming/bottom-up-tables) that never forms
  the huge factorials.
- **Follow-up: combinations of a list of items** instead of 1 to `n`: run the same search over
  the indices.
- **Follow-up: only the combinations with a given sum.** Pass the remaining sum and stop early
  when it can't be reached: [Combination Sum III](#/algo/problem/a210_combination_sum_iii).
