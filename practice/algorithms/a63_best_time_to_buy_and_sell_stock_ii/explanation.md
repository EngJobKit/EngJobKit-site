## Understand the problem

Unlike [Best Time to Buy and Sell Stock](#/algo/problem/a03_best_time_to_buy_and_sell_stock),
which allows one trade, this allows any number, as long as they don't overlap: sell before you
buy again.

| `prices` | Answer | A best plan |
|---|---|---|
| `[3, 8, 2, 6, 7]` | 10 | 3 to 8, then 2 to 7 |
| `[2, 4, 6, 9]` | 7 | 2 to 9 |
| `[9, 7, 7, 2]` | 0 | no trades |
| `[1, 9, 1, 9, 1, 9]` | 24 | three trades of 8 |
| `[5]` | 0 | one day: no trade is possible |

The problem asks for the profit only, not the trades, and that's a hint: many different plans
reach the same total (Example 2 has two).

## Brute force

Each day you either hold a share or you don't, so there are up to 2^n plans; trying them all is
exponential. A dynamic program cuts that down. Let `best[j]` be the most profit by the end of day
`j` holding nothing. On day `j` you either sell nothing (`best[j - 1]`), or you sell a share bought
on some earlier day `i`, after making `best[i]` before buying:

```python
best = [0] * len(prices)
for j in range(1, len(prices)):
    best[j] = best[j - 1]
    for i in range(j):  # the day the last trade bought
        best[j] = max(best[j], best[i] + prices[j] - prices[i])
return best[-1]
```

That's correct, and **O(n²)**: too slow for 10^5 days. The inner loop asks "which buy day was
best?", and it turns out no day needs that question at all.

## The key insight: a trade is a sum of daily changes

The profit of buying on day `i` and selling on day `j` telescopes into the changes between them:

`prices[j] - prices[i] = (prices[i+1] - prices[i]) + (prices[i+2] - prices[i+1]) + ... + (prices[j] - prices[j-1])`

So every trade is a run of consecutive daily changes, and a plan's profit is the sum of the daily
changes it holds through. Two consequences:

- **No plan beats the sum of all positive daily changes.** A plan holds through some days and not
  others; at best it holds through every rise and no fall.
- **That sum is reachable.** Buy at the start of every rising day and sell at its end. Selling and
  buying back on the same day is allowed, and a run of rises merges into one longer trade.

`prices = [3, 8, 2, 6, 7]`:

```array
label: prices
values: 3 8 2 6 7
---
label: change
values: _ +5 -6 +4 +1
highlight: 1 3 4
caption: take the rises: 5 + 4 + 1 = 10
```

The rises on days 3 and 4 (+4, +1) are one trade from 2 to 7, held through two rising days. The
fall of 6 on day 2 is never held.

This is a [greedy](#/algo/learn/patterns/greedy) algorithm: each day is decided on its own, with
no look-ahead, and the telescoping sum is the proof that the local choices add up to the best
total.

### The same answer as a dynamic program

The greedy is specific to this version. The general tool, which also solves the variants with
fees, cooldowns or a limit on trades, is a DP with two states per day, updated together:

- `cash`: the most profit so far, holding no share.
- `hold`: the most profit so far, holding one share (its price already paid).

Start with `cash = 0` and `hold = -infinity` (no share yet). Each day, first
`cash = max(cash, hold + price)` (sell today or don't), then `hold = max(hold, cash - price)`
(buy today or don't; using the new `cash` allows selling and buying back on the same day). The
answer is the final `cash`.

```grid
collabels: 3 8 2 6 7
rowlabels: cash hold
0 5 5 9 10
-3 -3 3 3 3
highlight: 0,4
caption: each column is a day's price; cash on the last day is 10
```

Both are O(n). The DP is what to reach for when the problem changes; the greedy is the neat answer
for this version, and recognizing that the DP's state collapses into "take every rise" is the kind
of insight [greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp) describes.

## The solution

```solution
```

**Why it's correct.** Any plan's profit is the sum of the daily changes over the days it holds a
share. Leaving out a falling day can only help, and adding a rising day can only help, so the sum
of all rises is an upper bound on every plan. The plan "hold over exactly the rising days" earns
that bound, so it's the maximum.

Trace `[1, 3, 2, 4, 3, 5]`: the changes are `+2, -1, +2, -1, +2`, so the answer is 6. The single
best trade, 1 to 5, earns only 4: selling at each local peak and buying back at the next dip adds
the two dips back in.

The loop starts at day 1, since day 0 has no change before it. A single day gives an empty loop
and a profit of 0 with no special case.

## Complexity

- **Time: O(n).** One pass over the daily changes.
- **Space: O(1).** One running total.

## Pitfalls and variations

- **Finding peaks and valleys by hand.** Walking to each local minimum, then to the next local
  maximum, works but invites off-by-one bugs on plateaus (`[1, 1, 3, 3, 2, 2, 5]`) and at the
  ends. Summing the rises gives the same answer with no special cases.
- **Treating it as the one-trade problem.** `max(prices) - min(prices)`, or the single best trade,
  misses the extra trades: `[1, 9, 1, 9]` earns 16, not 8.
- **A fee per trade:** taking every rise now pays the fee for each one, so the greedy breaks. Use
  the two-state DP with `cash = max(cash, hold + price - fee)`.
- **A cooldown day after each sale:** the DP's buy must use the `cash` from two days earlier.
- **At most two trades, or at most k:** one `cash` and `hold` pair per trade number, O(n · k).
  With k of at least n / 2, it becomes this problem.
