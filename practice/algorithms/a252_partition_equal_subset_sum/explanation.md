## Understand the problem

Split the numbers into two groups with the same sum. If the total is `T`, each group must sum to
`T / 2`, so:

- an **odd total** is impossible straight away;
- with an even total, the question becomes "**is there a subset that adds up to `T / 2`?**" If
  one exists, the numbers left out add up to the other `T / 2`.

| `nums` | Total | Answer | Why |
|---|---|---|---|
| `[3, 1, 4, 2]` | 10 | `True` | `3 + 2 = 1 + 4 = 5` |
| `[2, 3, 9]` | 14 | `False` | no subset makes 7 |
| `[1, 2, 4]` | 7 | `False` | odd total |
| `[10, 1, 2, 3]` | 16 | `False` | 10 alone is more than 8, the rest only 6 |
| `[3, 3, 2, 2, 2]` | 12 | `True` | `3 + 3 = 2 + 2 + 2` |

A greedy rule such as "put each number, largest first, on the lighter side" fails on the last
row: it pairs a 3 with a 2 on each side and ends at 7 against 5. Choices interact, which points to
search or DP ([greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).

## Brute force: take or leave each number

Walk through the numbers and branch on each one: put it in the subset or leave it out, tracking
how much is still needed:

```python
def go(i: int, left: int) -> bool:
    if left == 0:
        return True  # this subset hits the target exactly
    if i == len(nums) or left < 0:
        return False  # out of numbers, or overshot
    return go(i + 1, left - nums[i]) or go(i + 1, left)


answer = sum(nums) % 2 == 0 and go(0, sum(nums) // 2)
```

That is up to 2^n subsets. When the answer is `True`, a lucky order can find a subset quickly,
but a `False` answer has to rule out every subset. With `[100] + [1] * 98` the target is 99, the
100 overshoots at once, and the 98 ones can never reach 99: the recursion tries all 2^98 subsets
of the ones before it gives up.

## The key insight: only the sum so far matters

Ask the memo question: partway through, what does the rest of the search need to know? Only the
index of the next number and how much is still needed. *Which* numbers produced the sum is
irrelevant ([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)).
Thousands of different subsets of the 98 ones above leave the same `(i, left)`, and the plain
recursion re-explores each one.

The sums are small: at most `T / 2 <= 200 × 100 / 2 = 10,000`. So there are at most
`n × (target + 1)` states. Memoizing `go(i, left)` already gives a polynomial solution. Bottom-up,
it's a [0/1 knapsack](#/algo/learn/dynamic-programming/knapsack-and-coin-problems) table:
`reachable[k][s]` is `True` when some subset of the first `k` numbers adds up to `s`. Each row
comes from the one above: `s` was reachable without the new number `x`, or `s - x` was. For
`[3, 1, 4, 2]` with target 5:

```grid
collabels: 0 1 2 3 4 5
rowlabels: {} +3 +1 +4 +2
T F F F F F
T F F T F F
T T F T T F
T T F T T T
T T T T T T
highlight: 3,5
path: 2,1 3,5
caption: row +4: reachable[5] because reachable[5 - 4] = reachable[1] was T above
```

Row `+3` adds sum 3 to `{0}`. Row `+1` adds 1 and 4 (from 0 and 3). Row `+4` reaches 5 from 1,
which means `1 + 4`: the answer is `True` as soon as the target column turns `T`.

## One row is enough, if you walk it downwards

Each row reads only the row above it, so a single array can be updated in place, one number at a
time. The catch is the direction. Updating `reachable[s]` from `reachable[s - x]` must read the
value from *before* `x` was added. Walking `s` downwards guarantees that: `s - x < s` hasn't been
touched yet in this pass. Walking upwards reads cells that were just set using `x`, so `x` gets
used again. With `nums = [2]`, target 4:

```array
label: upwards
values: T F T F T
highlight: 2 4
caption: s=2 from 0, then s=4 from 2, which already used the 2: 2 + 2, wrong
---
label: downwards
values: T F T F F
highlight: 2
caption: s=4 reads cell 2 before it changes (F), then s=2 from 0: correct
```

Upwards is exactly the loop for unlimited copies of each number, as in
[Coin Change](#/algo/problem/a05_coin_change). Downwards is "each number at most once."

## The solution

```solution
```

The early exit returns as soon as the target is reachable, which skips the remaining numbers
when a split is found early. When there is no split, every number is processed.

**Why it's correct.** After processing the first `k` numbers, `reachable[s]` is `True` exactly
when some subset of them adds up to `s`. That holds for `k = 0` (only the empty subset, sum 0).
A subset of the first `k + 1` numbers either leaves out the new `x` (already marked) or contains
it, and then the rest of it adds up to `s - x` using only the first `k` numbers, which is what the
downward walk reads. So at the end, `reachable[target]` answers the question.

## Complexity

- **Time: O(n × target)**, with `target = T / 2 <= 10,000`: at most 200 × 10,000 = 2 million
  steps. This is *pseudo-polynomial*: polynomial in the size of the numbers, not in the length
  of their binary encoding. With values up to 10^9, the table would be impossibly large.
- **Space: O(target)** for the one row; O(n × target) for the full table or a memo.

## Pitfalls and variations

- **Walking upwards** uses a number twice and answers `True` for `[2, 3, 9]`-style inputs that
  have no split (it can make 7 from 2 + 2 + 3).
- **Forgetting the odd check.** With an odd total, `T // 2` rounds down and a subset may well
  reach it: `[1, 2, 4]` has `1 + 2 = 3 = 7 // 2`, yet no equal split exists.
- **Memo without the index.** A top-down memo keyed only by `left` mixes up "7 still needed
  using numbers 3 onwards" with "7 still needed using numbers 5 onwards". The key is
  `(i, left)`. The recursion is at most `n = 200` calls deep, which is fine in every language.
- **Bitset trick.** In Python, an integer can hold the whole row: start with `bits = 1` and do
  `bits |= bits << x` for each number. The answer is bit `target`. The same idea is
  `std::bitset` in C++ and `BitSet` in Java, and it runs about 64 times faster than booleans.
- **Smallest difference between the two groups** (as in splitting stones into two piles): fill
  the same table, then take the largest reachable `s <= T / 2`; the answer is `T - 2s`.
- **Assign `+` or `-` to every number to reach a target**: the plus group must sum to
  `(T + target) / 2`, so it's the same subset-sum question, often asked as "count the ways"
  (add counts instead of or-ing booleans).
- **Split into `k` equal groups**: no longer a small table. The usual answer is backtracking with
  pruning, or a DP over bit masks of used numbers for small `n`.
