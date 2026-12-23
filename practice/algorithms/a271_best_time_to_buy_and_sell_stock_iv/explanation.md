## Understand the problem

This is the general form of the stock problems: with `k = 1` it's
[Best Time to Buy and Sell Stock](#/algo/problem/a03_best_time_to_buy_and_sell_stock), with
`k = 2` it's [III](#/algo/problem/a270_best_time_to_buy_and_sell_stock_iii). The trades can't
overlap, since we hold at most one share, and any number from 0 to `k` of them is allowed.

| `k` | `prices` | Answer | Best plan |
|---|---|---|---|
| 2 | `[4, 1, 5, 2, 9, 6, 7]` | 11 | 1 → 5 and 2 → 9 |
| 3 | `[4, 1, 5, 2, 9, 6, 7]` | 12 | add 6 → 7 |
| 1 | `[4, 1, 5, 2, 9, 6, 7]` | 8 | 1 → 9: one trade spans two rises |
| 10^9 | `[3, 1, 4, 1, 5]` | 7 | every rise: 1 → 4 and 1 → 5 |
| 3 | `[9, 8, 6, 3, 1]` | 0 | don't trade |

Two things to notice before designing anything. First, the best plan for a given `k` isn't the
`k` biggest rises: with `k = 1` above, one trade from 1 to 9 beats any single rise. Second, `k`
can be enormous. A trade needs a buy day and a later sell day, and two trades can't share their
rising stretch, so `n` days allow at most `n // 2` useful trades. Any `k` beyond that is the same
as unlimited trades.

## Brute force: buy, sell or wait, every day

Walk through the days. On each day you either do nothing, or make the next move: buy if you hold
nothing and have trades left, sell if you hold a share. The state is the day, the trades left and
whether you hold a share:

```python
def best(i: int, left: int, holding: bool) -> int:
    if i == len(prices) or left == 0:
        return 0  # no days or no trades left
    wait = best(i + 1, left, holding)
    if holding:
        return max(wait, prices[i] + best(i + 1, left - 1, False))  # sell today
    return max(wait, -prices[i] + best(i + 1, left, True))  # buy today


answer = best(0, k, False)
```

Every day branches in two, so without a memo this is **O(2^n)**. With a memo on
`(i, left, holding)` it becomes O(n × k), which is already the right complexity. But the memo
holds up to `2 × n × k` entries, the recursion is `n` calls deep (3,000 here, more than Java or
C++ can safely go in the browser), and a `k` of 10^9 has to be capped first. A bottom-up version
fixes all three.

## A table that is one loop too slow

A natural table: `best[t][i]` is the most profit with at most `t` trades within days `0..i`. On
day `i` either we don't sell, giving `best[t][i - 1]`, or we sell the last trade today, having
bought it on some earlier day `j` with the profit of at most `t - 1` trades made by then:

```
best[t][i] = max(best[t][i - 1],
                 max over j < i of  prices[i] - prices[j] + best[t - 1][j])
```

The inner maximum looks at every buy day for every sell day: **O(k × n²)**. With 3,000 days and
`k = 100`, that's 450 million steps. Look at one cell of Example 1, `best[2][4]`: selling the
second trade on day 4 at price 9. The candidates are `best[1][j] - prices[j]` for each earlier day:

```array
label: candidate
values: -4 -1 -1 2
highlight: 3
caption: best[1][j] - prices[j]: buying at 2 on day 3, after a profit of 4
```

So `best[2][4] = max(best[2][3], 9 + 2) = max(4, 11) = 11`. Now the key observation: when we
move on to day 5, the candidate list for `best[2][5]` is the same list plus **one** new entry,
for `j = 4`. Recomputing the maximum from scratch every day is the wasted loop.

## The key insight: keep the best buy as a running maximum

Keep, for each `t`, the maximum of `best[t - 1][j] - prices[j]` over the days so far, and update
it by one comparison per day. That running maximum has a meaning of its own: the best profit so
far for someone **holding** the share of trade `t`. Call it `buy[t]`, and call `best[t][i]`, for
the current day, `sell[t]`:

```
buy[t]  = max(buy[t],  sell[t - 1] - p)    # hold trade t: keep holding, or buy today
sell[t] = max(sell[t], buy[t] + p)         # at most t trades done: keep, or sell today
```

These are exactly the four running values of Stock III, stretched to `2k`: a chain of states
buy, sell, buy, sell, each reachable from the one before it
([state machines](#/algo/learn/dynamic-programming/state-machines)). Each day updates the chain
from `t = 1` to `t = k` in O(k), so the whole thing is **O(n × k)**, and only the current day's
values are kept ([saving space](#/algo/learn/dynamic-programming/saving-space)). Here are the
values at the end of each day for Example 2, `k = 3`:

```grid
collabels: 4 1 5 2 9 6 7
rowlabels: buy1 sell1 buy2 sell2 buy3 sell3
-4 -1 -1 -1 -1 -1 -1
0 0 4 4 8 8 8
-4 -1 -1 2 2 2 2
0 0 4 4 11 11 11
-4 -1 -1 2 2 5 5
0 0 4 4 11 11 12
highlight: 0,1 1,2 2,3 3,4 4,5 5,6
caption: buy 1, sell 5 (4), buy 2 (2), sell 9 (11), buy 6 (5), sell 7 (12)
```

Follow the highlighted cells: each one is the step that set it, and together they spell out the
best plan. The `sell2` row is the answer for `k = 2` (11), and the `sell1` row for `k = 1` (8).

## Huge k: take every rise

When `k >= n // 2`, the trade limit can't bind, and the problem becomes "unlimited trades". Then
the best plan holds through every rising day and sits out every falling one: its profit is the
sum of all positive day-to-day changes, an O(n) greedy pass
([when DP collapses to greedy](#/algo/learn/dynamic-programming/when-dp-collapses-to-greedy)). Doing this check
first matters for more than speed: with `k = 10^9`, allocating `buy` and `sell` arrays of size
`k + 1` would need gigabytes.

```array
label: prices
values: 3 1 4 1 5
highlight: 1 2 3 4
caption: k = 10^9: take every rise, (4 - 1) + (5 - 1) = 7
```

## The solution

```solution
```

Why it's correct: by induction over the days, `sell[t]` is the best profit of any plan with at
most `t` trades completed by today, and `buy[t]` the best profit of any plan that has bought the
share of trade `t` and not sold it yet. Each either keeps yesterday's best (do nothing today) or
takes the previous state's best plus today's move. A same-day buy and sell adds 0, so it never
creates profit, and it lets `sell[t]` include plans with fewer trades.

## Complexity

- **Time: O(n × min(k, n / 2)).** The DP runs only when `k < n // 2`, with `k` updates a day; the
  greedy is O(n). At most 3,000 × 1,499, about 4.5 million updates, and for `k = 100` only
  300,000.
- **Space: O(min(k, n))** for the two arrays. The memoized recursion needs O(n × k) entries plus an
  `n`-deep stack, which is why the bottom-up loop is the one to write in Java and C++.

## Pitfalls and variations

- **Not capping `k`.** Arrays of size `k + 1`, or a loop to `k`, fail with `k = 10^9`. Say the
  `n // 2` argument out loud: it's what the interviewer is waiting for.
- **The O(k × n²) table** is correct and a reasonable first step. Then point at the inner maximum:
  it only gains one candidate per day, so it can be carried along.
- **Initial values.** `buy[t]` starts at minus infinity, "impossible yet", and `sell[t]` at 0. In
  Java and C++ use something like `INT_MIN / 2`, so that adding a price can't overflow.
- **Update order.** Going from `t = 1` up to `k` within a day reads values already updated today,
  which only adds same-day trades worth 0. Going down from `k`, or using copies of yesterday's
  arrays, gives the same answer.
- **A fee per trade or a cooldown**: subtract the fee when selling, or add a cooldown state. With
  unlimited trades and a fee, two states are enough:
  [with transaction fee](#/algo/problem/a273_best_time_to_buy_and_sell_stock_with_transaction_fee).
- **Return the trades**: keep the full `n × k` tables, then walk back from `sell[k]` on the last
  day, recording where each value was set, as the highlighted cells show.
