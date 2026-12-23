## Understand the problem

We pick some elements of `candidates`, each at most once, so that they add up to `target`. What
we return are the **values** picked, so two picks that differ only in which copy of a value they
used are the same combination.

Sort Example 1 first, `candidates = [4, 1, 3, 2, 1, 5]` with `target = 6`, and list what adds up
to 6:

| Combination | Elements it can use (sorted: `[1, 1, 2, 3, 4, 5]`) |
|---|---|
| `[1, 1, 4]` | both 1s and the 4 |
| `[1, 2, 3]` | either 1, the 2 and the 3 |
| `[1, 5]` | either 1 and the 5 |
| `[2, 4]` | the 2 and the 4 |

Six different sets of positions add up to 6, but only four combinations of values: `[1, 2, 3]`
and `[1, 5]` can each be made with either 1.

Things to say out loud:

- **Each element is used at most once**, unlike [Combination Sum](#/algo/problem/a47_combination_sum).
  A value may repeat in a combination only as often as it repeats in `candidates` (Example 3).
- **Equal values are interchangeable.** The answer must list each combination once, however many
  ways the positions can produce it (Example 2: six pairs of 3s, one answer).
- **All values are positive**, so the amount left only shrinks and a value bigger than it can
  never be used.
- **Nothing may add up**: return `[]`.

## Brute force: search the positions, then remove the repeats

Treat the elements as distinct and run the subsets search with a target: choose elements left to
right, recurse with `i + 1`, and record the path when nothing is left to fill. Sort each answer
and keep it in a set so that each combination is returned once:

```python
def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
    candidates = sorted(candidates)
    found = set()
    path = []

    def build(start, remaining):
        if remaining == 0:
            found.add(tuple(path))  # path is sorted, so equal combinations look the same
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            build(i + 1, remaining - candidates[i])
            path.pop()

    build(0, target)
    return [list(c) for c in found]
```

It's correct, and it even prunes. But it builds each combination once **per set of positions**
that makes it, and with many equal values that number explodes:

| `candidates` | `target` | Answers | Position sets the brute force builds |
|---|---|---|---|
| ten 1s | 5 | 1 | 252 |
| twenty 1s | 10 | 1 | 184,756 |
| a hundred 1s | 30 | 1 | about 3 × 10²⁵ |

The set hides the repeats from the output, but every one of them is still built first.

## The key insight: try each value once in each place

Look at where the repeats come from. `[1, 5]` appears twice because the first element of the
combination can be either copy of 1, and both choices lead to the same searches below them. The
fix is a rule about one place in the combination at a time: **in a given place, try each value
once.** With `candidates` sorted, the copies of a value are side by side, so "this value was
already tried here" is one comparison with the element before it:

```python
if i > start and candidates[i] == candidates[i - 1]:
    continue  # same value as the previous option in this loop: already tried in this place
```

The test is `i > start`, not `i > 0`, and that is what keeps `[1, 1, 4]`. Here is the rule on
`candidates = [1, 2, 1, 3]` (sorted: `[1, 1, 2, 3]`), `target = 4`:

```array
label: candidates
values: 1 1 2 3
pointers: start=0 i=1
highlight: 1
caption: first place, path = []: i > start and 1 equals the 1 before it. Skip
---
label: candidates
values: 1 1 2 3
pointers: start=1
highlight: 0 1
caption: second place, path = [1]: i = start = 1 is the first option here. Take it
```

In the first place the second 1 is a repeat: the first 1 has already been tried there, with the
second 1 still available after it. In the second place, after a 1, the second copy is the
**first** option the loop offers, so it is taken and `[1, 1, ...]` is explored once.

The whole search, with the skipped branch in grey:

```mermaid
flowchart TD
  R["[ ]<br/>4 left"] -->|1| A["[1]<br/>3 left"]
  R -.->|second 1| S["skipped:<br/>would find [1, 3] again"]:::muted
  R -->|2| B["[2]<br/>2 left"]
  R -->|3| C["[3]<br/>1 left"]
  A -->|1| AA["[1, 1]<br/>2 left"]
  A -->|2| AB["[1, 2]<br/>1 left"]
  A -->|3| AC["[1, 3]<br/>0 left"]:::good
  AA -->|2| AAB["[1, 1, 2]<br/>0 left"]:::good
```

Green nodes are answers. `[1, 2]`, `[2]` and `[3]` are dead ends: the next value they may use is
already too big (or there is none), so their loops stop at once. On the hundred 1s, the same
rule makes 31 calls, one per length of `[1, 1, ..., 1]`, instead of about 10²⁵.

## The solution

```solution
```

**Why it's correct.** Nothing is missing: write any combination in sorted order and, for each
value, use its leftmost copies. Every choice is then either the copy at `start` or the first copy
of its value after `start`, and the skip rule passes both, so the search reaches it. Nothing is
repeated: within one loop the values tried are all different, so two different paths differ in
the value they put in some place, and two sorted lists that differ in some place are different
combinations.

**Watch for these.** The sort must come before the search: the skip only compares neighbors,
and the `break` assumes every later candidate is at least as big. The skip uses `continue` (a
later, different value may still fit) and the size check uses `break` (nothing later fits).

## Complexity

Let `n = len(candidates)` and `T = target`.

- **Time.** Each call is a different combination (a different sorted list of values) with a sum
  of at most `T`, so there are at most as many calls as such partial combinations, and a call's
  loop runs over at most `n` elements. In the worst case, all values distinct and small,
  that is O(n · 2ⁿ), as for subsets. Two things keep it small here: equal values no longer
  multiply the work, and a path can't be longer than `T` numbers because each is at least 1. Add
  O(n log n) for the sort and the copying of each answer.
- **Space: O(T)** for `path` and the call stack, plus O(n) for the sorted copy, besides the
  output.

## Pitfalls and variations

- **`i > 0` instead of `i > start`.** It forbids using any repeated value twice: Example 1 loses
  `[1, 1, 4]` and Example 2 returns `[]`.
- **Skipping with `candidates[i] == candidates[i + 1]`** (looking ahead) keeps the *last* copy in
  each run instead of the first. Combined with `i + 1` recursion, it loses the combinations that
  use several copies.
- **Deduplicating with a set** instead of the skip rule. The output is right, the work is not
  (the table above), and an interviewer will ask for the skip.
- **Recursing with `i` instead of `i + 1`** turns it into Combination Sum, where an element can
  be reused: `[2, 5, 8]` with target 4 would return `[[2, 2]]`.
- **Follow-up: count the combinations.** Group the equal values: a value `v` with `m` copies is
  used 0 to `m` times. That is a bounded
  [knapsack](#/algo/learn/dynamic-programming/knapsack-and-coin-problems) over the distinct
  values, O(distinct values × T × m), with no listing at all.
- **Follow-up: exactly `k` numbers.** Pass how many are still to choose and stop when it reaches
  0, as in [Combination Sum III](#/algo/problem/a210_combination_sum_iii).
- **Follow-up: negative numbers.** The amount left can go back up, so neither the `break` nor the
  "too big" check is valid; the search has to go to the end of the list. Each element is still
  used once, so it terminates.
- **The same skip** fixes every "the input has duplicates" variant: it is how
  [Subsets II](#/algo/problem/a206_subsets_ii) avoids repeated subsets.
