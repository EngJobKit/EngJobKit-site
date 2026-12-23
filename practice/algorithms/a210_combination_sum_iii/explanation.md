## Understand the problem

Two conditions at once: exactly `k` digits, all different, from 1 to 9, and a sum of exactly `n`.
For `k = 2`, `n = 10`:

| First digit | Second digit | Allowed? |
|---|---|---|
| 1 | 9 | yes |
| 2 | 8 | yes |
| 3 | 7 | yes |
| 4 | 6 | yes |
| 5 | 5 | no: the same digit twice |

Pairs like `[9, 1]` are the same sets in another order, so they don't count again.

Things to say out loud:

- **Some `n` are out of reach.** The smallest possible sum is 1 + 2 + ... + k and the largest is
  9 + 8 + ... down `k` digits. Outside that range the answer is `[]` (Example 3).
- **The search space is tiny**: the digits 1 to 9 have 2⁹ = 512 subsets. Any reasonable approach
  is fast, so what an interviewer listens for is a clean search with sensible pruning.
- **`k = 9`** uses every digit, so only `n = 45` has an answer.

## Brute force: every subset of the digits

Number the subsets of `{1, ..., 9}` from 0 to 511, bit `d - 1` meaning "digit `d` is in", and keep
those with `k` digits and the right sum:

```python
def combinationSum3(self, k: int, n: int) -> list[list[int]]:
    out = []
    for mask in range(1 << 9):
        digits = [d for d in range(1, 10) if mask >> (d - 1) & 1]
        if len(digits) == k and sum(digits) == n:
            out.append(digits)
    return out
```

With 9 digits this is honestly fine, and worth saying in an interview: 512 masks, a few thousand
steps. See [bitmasks as sets](#/algo/learn/data-structures/bitmasks-as-sets). Its weakness shows
when the digits go up to `m` instead of 9: it always costs 2ᵐ, even when the answer is empty.
The search below only explores sets that can still work.

## The key insight: Combinations with a running sum

This is [Combinations](#/algo/problem/a209_combinations) with a second condition, and the same
shape as [Combination Sum](#/algo/problem/a47_combination_sum) with each candidate used once.
Build each set in increasing order: a call gets `start`, the smallest digit still allowed, and
`remaining`, the amount still to reach. It tries each digit `x` from `start` up and recurses with
`x + 1` and `remaining - x`.

Two rules end a branch:

- **The path holds `k` digits.** Record it if `remaining` is 0. Either way, go no deeper.
- **`x` is bigger than `remaining`.** Every later digit is bigger still, so the loop stops
  (`break`, not `continue`).

The whole search for `k = 2`, `n = 5`. Green paths are answers; grey ones end without one:

```mermaid
flowchart TD
  R["[ ]<br/>5 left"] -->|1| A["[1]<br/>4 left"]
  R -->|2| B["[2]<br/>3 left"]
  R -->|3| C["[3]<br/>2 left"]:::muted
  R -->|4| D["[4]<br/>1 left"]:::muted
  R -->|5| E["[5]<br/>0 left"]:::muted
  A -->|2| A2["[1, 2]<br/>2 left"]:::muted
  A -->|3| A3["[1, 3]<br/>1 left"]:::muted
  A -->|4| A4["[1, 4]<br/>0 left"]:::good
  B -->|3| B3["[2, 3]<br/>0 left"]:::good
```

`[1, 2]` and `[1, 3]` have their two digits but don't reach 5. `[3]`, `[4]` and `[5]` are dead
ends: the next digit allowed is already bigger than what's left, so their loops stop at once. And
the root stops after 5, since 6 is more than 5. Ten calls in all.

## The solution

```solution
```

**Why it's correct.** Write any valid set in increasing order. Each of its digits is at least
`start` (it is bigger than the one before) and at most `remaining` (the digits after it are
positive), so the loop offers it and the search follows the set to the end. A set has one
increasing order, so it is recorded once.

## Pruning further

The `break` cuts branches that overshoot. Nothing yet cuts branches that **can't get high
enough**: for `k = 3`, `n = 30` the search above makes 130 calls to find nothing. Two bounds fix
both directions. When `need` digits are still to choose:

- the **smallest** sum they can make, starting from `x`, is `x + (x + 1) + ... + (x + need - 1)`.
  If that is more than `remaining`, stop the loop;
- the **largest** sum they can make is `9 + 8 + ... + (10 - need)`. If that is less than
  `remaining`, return at once.

```python
def can_still_reach(start, need, remaining):
    if need == 0:
        return remaining == 0
    smallest = need * start + need * (need - 1) // 2
    largest = need * (19 - need) // 2
    return 10 - need >= start and smallest <= remaining <= largest
```

| `k`, `n` | Answers | Calls, `break` only | Calls, both bounds |
|---|---|---|---|
| 3, 30 | 0 | 130 | 1 |
| 4, 11 | 1 | 52 | 6 |
| 9, 45 | 1 | 512 | 10 |
| worst over all inputs | | 512 | 62 |

With nine digits the difference is invisible, and the tests don't time this problem. Mention the
bounds in an interview anyway: they are what keeps the search fast when the digits run to 100.

## Complexity

- **Time: O(1)**, since the digits are fixed. Each call is a different set of digits, so there
  are at most 2⁹ = 512 calls, and each answer is copied in O(k). With digits from 1 to `m`, the
  calls are at most the sets of up to `k` digits, and the bounds cut that much further.
- **Space: O(k)** for the path and the call stack, besides the output.

## Pitfalls and variations

- **Recording before checking the length.** Stopping as soon as `remaining == 0` returns sets of
  the wrong size: for `k = 3`, `n = 5`, `[1, 4]` would be recorded.
- **Recursing with `x` instead of `x + 1`.** A digit could repeat, and `[5, 5]` would appear.
- **`continue` instead of `break`** for a digit that is too big is correct but slower: the later
  digits are bigger, so none of them can fit either.
- **Not returning at `k` digits.** The path grows past `k`, and with no other stop it explores
  every longer set for nothing.
- **Follow-up: digits from 1 to `m`, or any list of distinct numbers.** The same search; sort the
  numbers first so that `break` stays valid.
- **Follow-up: how many sets?** Count with a DP over (digits considered, digits used, sum): a
  [0/1 knapsack](#/algo/learn/dynamic-programming/knapsack-and-coin-problems) with one more
  dimension for the count.
- **Follow-up: numbers may repeat.** Recurse with `x` instead of `x + 1`: that is
  [Combination Sum](#/algo/problem/a47_combination_sum) with a fixed length. With repeated values
  in the input, add the skip rule of [Combination Sum II](#/algo/problem/a204_combination_sum_ii).
