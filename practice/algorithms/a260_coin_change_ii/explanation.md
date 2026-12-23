## Understand the problem

We count the different piles of coins (how many of each value) that add up to `amount`. The order
in which the coins are paid doesn't matter, and each value can be used any number of times.

| `amount` | `coins` | Answer | The combinations |
|---|---|---|---|
| 6 | `[1, 2, 3]` | 7 | listed in the statement |
| 7 | `[2, 4]` | 0 | even coins never make an odd amount |
| 0 | `[5]` | 1 | the empty pile |
| 4 | `[1, 2, 3]` | 4 | `1+1+1+1`, `1+1+2`, `2+2`, `1+3` |
| 3 | `[5]` | 0 | the only coin is too big |
| 5 | `[1, 5]` | 2 | five 1s, or one 5 |

The amount 0 always has exactly one combination, whatever the coins. That base case is what every
other count is built from.

## The trap: counting sequences

[Coin Change](#/algo/problem/a05_coin_change) chose "the last coin" from all the coins, and the
same idea for counting looks natural: `count(a) = count(a - c1) + count(a - c2) + ...`. But for
`amount = 4` and `[1, 2, 3]` it returns 7, not 4, because it counts `1 + 3` and `3 + 1` as
different ways:

```mermaid
flowchart TD
  A["count(4)"] -->|"last coin 1"| B["count(3)"]
  A -->|"last coin 3"| C["count(1)"]
  B -->|"last coin 3"| D["count(0) = 1: 3 + 1"]:::warn
  C -->|"last coin 1"| E["count(0) = 1: 1 + 3"]:::warn
```

That recursion counts *ordered sequences*, which is a different problem:
[Permutation Sum](#/algo/problem/a20_permutation_sum). To count each combination once, every
combination must be built in exactly one way.

## Brute force: decide the coins one value at a time

Fix an order for the coin values and build every combination in that order: first decide how
many `coins[0]` it has, then how many `coins[1]`, and so on. One way to write that is a recursion
with two choices: use `coins[i]` once more and stay on it, or finish with it for good and move to
`coins[i + 1]`.

```python
def ways(i: int, left: int) -> int:  # combinations of coins[i:] that make `left`
    if left == 0:
        return 1  # paid exactly: the combination is complete
    if i == len(coins):
        return 0  # money left over and no coins left to use
    use = ways(i, left - coins[i]) if coins[i] <= left else 0  # one more coins[i]
    return use + ways(i + 1, left)  # or never use coins[i] again


answer = ways(0, amount)
```

Once the recursion moves past a coin it never uses it again, so `3 + 1` can't be built after
`1 + 3`: each combination is one path. That's also what makes it slow. Every complete combination
is a separate leaf returning 1, so the calls are at least the answer, and the tests include an
answer of over two billion. The same states come up along different paths, too. For
`amount = 4` and `[1, 2]`, `ways(1, 2)` (make 2 from the 2-coins) is reached twice, by paying two
1s or by skipping the 1s altogether:

```mermaid
flowchart TD
  A["ways(0, 4)"] -->|use 1| B["ways(0, 3)"]
  A -->|skip 1| C["ways(1, 4)"]
  B -->|use 1| D["ways(0, 2)"]
  B -->|skip 1| E["ways(1, 3)"]
  C -->|use 2| F["ways(1, 2)"]
  C -->|skip 2| G["ways(2, 4) = 0"]
  D -->|use 1| H["ways(0, 1)"]
  D -->|skip 1| I["ways(1, 2)"]
  class F,I warn
```

## The key insight: the state is (coin index, amount left)

The answer for `ways(i, left)` depends only on which coins are still allowed and how much is left
to pay, not on how we got there. So the memo key is the pair
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)), and there are
only `len(coins) × (amount + 1)` of them:

```python
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        return self.ways(coins, 0, amount, {})

    def ways(self, coins: list[int], i: int, left: int, memo: dict) -> int:
        if left == 0:
            return 1
        if i == len(coins):
            return 0
        if (i, left) not in memo:
            use = self.ways(coins, i, left - coins[i], memo) if coins[i] <= left else 0
            memo[(i, left)] = use + self.ways(coins, i + 1, left, memo)
        return memo[(i, left)]
```

Each state does O(1) work: **O(len(coins) × amount)** time. The recursion can go
`amount / smallest coin + len(coins)` calls deep, which is about 5,000 with a coin of 1. Python
handles that with a raised recursion limit, but the browser's Java and C++ stop after a few
thousand calls. The tests stay near 1,000, and the bottom-up version below has no recursion at
all.

## Bottom-up: add one coin value at a time

The order "all the first coins, then all the second" becomes the order of the outer loop
([combinations or permutations](#/algo/learn/dynamic-programming/combinations-or-permutations)).
Row by row, allow one more coin value. A cell is "the ways without this coin" (the cell above)
plus "the ways that use it at least once" (the cell one coin to the left in the same row, which
may already contain this coin). For Example 1:

```grid
collabels: 0 1 2 3 4 5 6
rowlabels: none 1 "1, 2" "1, 2, 3"
1 0 0 0 0 0 0
1 1 1 1 1 1 1
_ _ _ _ _ _ _
_ _ _ _ _ _ _
caption: no coins make only 0; with 1s, every amount has exactly one way
---
collabels: 0 1 2 3 4 5 6
rowlabels: none 1 "1, 2" "1, 2, 3"
1 0 0 0 0 0 0
1 1 1 1 1 1 1
1 1 2 2 3 3 4
_ _ _ _ _ _ _
highlight: 1,6 2,4 2,6
caption: allow 2s: ways(6) = 1 without a 2 + 3 that make 4 = 4
---
collabels: 0 1 2 3 4 5 6
rowlabels: none 1 "1, 2" "1, 2, 3"
1 0 0 0 0 0 0
1 1 1 1 1 1 1
1 1 2 2 3 3 4
1 1 2 3 4 5 7
highlight: 2,6 3,3 3,6
caption: allow 3s: 4 without a 3 + 3 that make 3 = 7, the answer
```

Each row reads only the row above and itself, so a single array works: for each coin `c`,
`ways[a] += ways[a - c]` for `a` going **up** from `c`. Going up matters. By the time we reach
`a`, `ways[a - c]` has already been updated for `c`, so it counts piles that already contain some
`c`s, and adding one more lets a coin repeat any number of times.

## The solution

```solution
```

Why it's correct: after the outer loop has handled coins `coins[0..j]`, `ways[a]` counts the
combinations of exactly those values that make `a`. Adding coin `c` splits the combinations of
the new set into those with no `c` (the old `ways[a]`) and those with at least one `c` (remove
one: a combination of the new set that makes `a - c`, the new `ways[a - c]`). Every combination
lands in exactly one of the two groups.

## Complexity

- **Time: O(len(coins) × amount).** At most 300 × 5,000 = 1.5 million additions.
- **Space: O(amount)** for one row. The memoized recursion uses O(len(coins) × amount) for the
  memo, plus its call stack.

## Pitfalls and variations

- **Loops the other way round.** Amounts outside and coins inside counts sequences: 7 instead of
  4 for `amount = 4` with `[1, 2, 3]`.
- **`ways[0] = 1`, not 0.** Without the empty combination nothing can ever be counted. It also
  makes `amount = 0` return 1.
- **Amounts downwards** (`a` from `amount` down to `c`) uses each coin at most once: that's the
  0/1 knapsack, a different problem.
- **Overflow.** The answer fits in 32 bits, but the counts for other amounts may not, as with even
  coins and an odd amount. Python doesn't care. Java's `int` wraps around, which keeps the answer
  right because only additions are involved; in C++ signed overflow is undefined, so use
  `unsigned` (or `uint64_t`), which wraps by definition.
- **Fewest coins** instead of the number of ways is [Coin Change](#/algo/problem/a05_coin_change):
  `min` instead of `+`, and there the loop order doesn't matter.
- **List the combinations** rather than count them: backtracking with a start index, as in
  [Combination Sum](#/algo/problem/a47_combination_sum). The output can be exponentially large, so
  no DP helps.
- **At most `k` of each coin**: loop the count `0..k` inside, or treat the copies as separate
  0/1 items.
- **Very large counts**: some versions ask for the answer modulo 1,000,000,007. Take the remainder
  after every addition.
