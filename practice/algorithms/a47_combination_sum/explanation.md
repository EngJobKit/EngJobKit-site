## Understand the problem

We choose candidates, as many of each as we like, until they add up to exactly `target`. What
makes two combinations different is **how many of each candidate** they use, not the order.

For `candidates = [3, 4, 5]`, `target = 12`:

| 3s | 4s | 5s | Combination |
|---|---|---|---|
| 4 | 0 | 0 | `[3, 3, 3, 3]` |
| 1 | 1 | 1 | `[3, 4, 5]` |
| 0 | 3 | 0 | `[4, 4, 4]` |

Things to say out loud:

- **All candidates are positive.** That guarantees the search ends: every choice makes the
  amount left smaller. With a 0 among them there would be infinitely many combinations.
- **No combination may exist** (Example 3): return `[]`.
- **One candidate can be enough**, once (`[9]` for 9) or repeated (`[7, 7, 7]` for 21).
- We need **every combination**, not the number of them. Counting is a different and easier
  problem (see the end).

## Brute force: try every candidate at every step

Pick any candidate that fits, subtract it, and repeat with what's left. The same combination
turns up in several orders, so keep the results in a set, sorted:

```python
def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
    found = set()
    path = []

    def build(remaining):
        if remaining == 0:
            found.add(tuple(sorted(path)))
            return
        for c in candidates:
            if c <= remaining:
                path.append(c)
                build(remaining - c)
                path.pop()

    build(target)
    return [list(w) for w in found]
```

It's correct, but it finds `[3, 4, 5]` six times, once per order, and longer combinations far
more often. With `candidates = [2, 3, 5, 7]`:

| `target` | Combinations | Sequences the brute force builds |
|---|---|---|
| 30 | 45 | 30,696 |
| 40 | 90 | 1,406,156 |
| 50 | 158 | 64,297,505 |

The answer grows slowly and the work grows about 45 times per row. All of the difference is
repeats.

## The key insight: never go back to an earlier candidate

Allow each combination to be built in **one order only**: the order of the candidates. Once we
have moved on to 5, we may take more 5s or something after 5, but never a 2 again. That is the
`start` index from [Subsets](#/algo/problem/a46_subsets), with one change. There, each element
could be used once, so the next call started at `i + 1`. Here the same candidate may be taken
again, so the next call starts at **`i`**:

| Next call starts at | Meaning |
|---|---|
| `0` | any candidate, any time: every order of every combination |
| `i` | this candidate again, or a later one: each combination once, with repeats |
| `i + 1` | only later ones: each candidate used at most once |

## Stop as soon as nothing fits

The second improvement is [pruning](#/algo/learn/patterns/pruning): don't start on a branch that
can't lead anywhere. A candidate bigger than the amount left can't be used. If the candidates
are **sorted**, neither can any after it, so the loop doesn't skip it: it stops.

```array
label: candidates
values: 2 5 9
pointers: start=1
highlight: 1
dim: 0 2
caption: 4 left to fill, from 5 on: 5 is too big, so stop. 9 is never looked at
```

Here is the whole search for Example 2, `candidates = [9, 2, 5]` (sorted: `[2, 5, 9]`) and
`target = 9`:

```mermaid
flowchart TD
  R["[ ]<br/>9 left"] -->|2| A["[2]<br/>7 left"]
  R -->|5| B["[5]<br/>4 left"]:::muted
  R -->|9| C["[9]<br/>0 left"]:::good
  A -->|2| AA["[2, 2]<br/>5 left"]
  A -->|5| AB["[2, 5]<br/>2 left"]:::muted
  AA -->|2| AAA["[2, 2, 2]<br/>3 left"]
  AA -->|5| AAB["[2, 2, 5]<br/>0 left"]:::good
  AAA -->|2| AAAA["[2, 2, 2, 2]<br/>1 left"]:::muted
```

Green nodes are answers. Grey nodes are dead ends, where the first candidate allowed is already
too big. Look at `[2, 5]`, with 2 left. A 2 would fit, but going back is not allowed, and
nothing is lost: `[2, 5, 2]` is `[2, 2, 5]`, which the branch to its left has found.

## The solution

```solution
```

**Why it's correct.** Write any combination in increasing order. The calls can choose its
numbers from left to right, since each is the same candidate as the one before or a later one,
and none is ever bigger than the amount left. So it is found. A combination has only one
increasing order, so it is found once.

**What a call costs.** At most one candidate is looked at and rejected per call (the one that
stops the loop). Without the sort, every call would go through all 30 candidates even with 1
left to fill.

## Complexity

Let `n` be the number of candidates, `T` the target and `m` the smallest candidate.

- **Time:** proportional to the number of nodes in the tree, plus O(T / m) to copy each
  combination found. A path has at most `T / m` numbers and each has at most `n` choices, so
  **O(n^(T/m))** is a safe upper bound, and a very loose one: the `start` index and the `break`
  remove most of that tree. On `[2, 3, 5, 7]` with target 50 it visits 2,374 nodes, against 200
  million for the brute force.
- **Space: O(T / m)** for `path` and the call stack, besides the output. With a candidate of 1
  and a target of 100, that's 100 levels deep.

In an interview, say that it is exponential because the output can be, give the bound on the
depth, and explain what the pruning saves. Nobody expects a tidy formula.

## Pitfalls and variations

- **Recursing with `i + 1`** forbids repeats: Example 1 would return only `[[3, 4, 5]]`.
- **Recursing with `start`** instead of `i` allows going back: `[4, 3, 5]` appears as well as
  `[3, 4, 5]`.
- **Using `break` without sorting.** On `[9, 2, 5]` with 5 left, the 9 would stop the loop before
  the 2 and the 5 are tried. Unsorted candidates need `continue`.
- **Checking `remaining < 0` at the top of the call** instead of before it. It's correct, but it
  makes a call for every candidate that doesn't fit, and the sorted `break` is lost.
- **Storing `path` without copying it**, or forgetting the `pop`: see
  [backtracking](#/algo/learn/patterns/backtracking).
- **Follow-up: each number may be used once, and the input has duplicates.** Recurse with
  `i + 1`, and skip `candidates[i]` when `i > start` and it equals `candidates[i - 1]`, so each
  value is tried once at each position.
- **Follow-up: exactly `k` numbers.** Pass how many are left to choose, and stop when it runs out.
- **Follow-up: how many combinations are there, or what is the fewest numbers needed?** Now only
  the amounts matter, not the lists, and different paths reach the same amount. That's
  [dynamic programming](#/algo/learn/dynamic-programming/knapsack-and-coin-problems):
  [Coin Change](#/algo/problem/a05_coin_change) for the fewest numbers, and
  [Permutation Sum](#/algo/problem/a20_permutation_sum) for the count when order matters.
