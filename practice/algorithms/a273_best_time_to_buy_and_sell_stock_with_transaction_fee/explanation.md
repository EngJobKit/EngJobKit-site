## Understand the problem

Trades are unlimited, as long as they don't overlap (one share at a time), but each completed
trade pays `fee` once. We return the total profit after fees, at least 0.

| `prices` | `fee` | Answer | Best plan |
|---|---|---|---|
| `[1, 6, 4, 9, 2, 8]` | 3 | 8 | 1 → 9 (5) and 2 → 8 (3) |
| `[1, 6, 4, 9, 2, 8]` | 0 | 16 | every rise: 1 → 6, 4 → 9, 2 → 8 |
| `[4, 6, 5, 7]` | 4 | 0 | the best trade gains 3, less than the fee |
| `[1, 9, 2, 8]` | 3 | 8 | two trades: the fall from 9 to 2 is worth a second fee |
| `[5, 7, 6, 8, 7, 9]` | 3 | 1 | one trade, 5 → 9: each rise alone is below the fee |

Without a fee, the answer is simply the sum of all the rises: hold on every rising day, stay out
on every falling one. The fee changes the question at every dip: is it better to sell before the
dip and buy again after it (gaining the depth of the dip, paying another fee), or to hold through
it (one trade, one fee)?

```array
label: prices
values: 1 6 4 9 2 8
highlight: 1 2
caption: 6 → 4 dips by 2, less than the fee of 3: hold through it
---
label: prices
values: 1 6 4 9 2 8
highlight: 3 4
caption: 9 → 2 dips by 7, more than the fee: sell at 9, buy again at 2
```

## Why the obvious rules fail

"Take every rise bigger than the fee" gets 0 on `[5, 7, 6, 8, 7, 9]` with a fee of 3: every
single rise is 2, but one long trade from 5 to 9 gains 4 and nets 1. "Sell whenever the price
drops" pays a fee at every shallow dip. Whether selling today is right depends on how far the price
falls next and how far it climbs after that, so a decision now depends on the future. That is
the signal for dynamic programming
([greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).

## Brute force

Try every plan: on each day, wait, or make the next move (buy if holding nothing, sell if holding
a share). Each day branches in two, so that's **O(2^n)**.

A table does better. Let `best[i]` be the most profit using only the days before `i`. On day `i`
either we don't sell, or we sell a share bought on some earlier day `j`, after the best plan for
the days before `j`:

```
best[i + 1] = max(best[i],  max over j <= i of  prices[i] - prices[j] - fee + best[j])
```

The inner maximum scans every buy day for every sell day: **O(n²)**, over a billion steps for
5 × 10^4 days. But notice that the inner maximum, of `best[j] - prices[j]`, only gains one new
candidate per day. Carried along as a running maximum, it is the best profit of someone who is
currently **holding** a share, and that's the idea of the solution.

## The key insight: two states, holding or not

At the end of any day you are in one of two situations, and the past matters only through the
best profit you can have in each
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)):

- `hold`: the best profit so far while holding a share (money spent on it counts as negative);
- `cash`: the best profit so far while holding nothing.

Each day, each state either stays put or is entered from the other state with a trade:

```mermaid
flowchart LR
  C(["cash<br/>holding nothing"]) -- "buy: -p" --> H(["hold<br/>holding a share"]):::accent
  H -- "sell: +p - fee" --> C
  C -- "wait" --> C
  H -- "wait" --> H
```

```
hold = max(hold, cash - p)          # keep holding, or buy today
cash = max(cash, hold + p - fee)    # keep the cash, or sell today and pay the fee
```

This is the [state machine](#/algo/learn/dynamic-programming/state-machines) form of DP, with the
smallest possible machine. Each day reads only the day before, so two variables replace the table
([running state](#/algo/learn/patterns/running-state-in-one-pass)). For Example 1:

```grid
collabels: 1 6 4 9 2 8
rowlabels: hold cash
-1 -1 -1 -1 3 3
0 2 2 5 5 8
highlight: 0,2 1,3 0,4 1,5
caption: hold through the dip at 4, sell at 9, buy at 2, sell at 8
```

The interesting cell is `hold` on the day the price is 4. Selling at 6 the day before put `cash`
at 6 - 1 - 3 = 2, and buying back at 4 would make `hold` 2 - 4 = -2. Holding the original share,
bought at 1, gives -1, which is better, so the DP holds through the dip. On the day the price is
2, buying back gives 5 - 2 = 3, much better than -1: the fall from 9 was worth the second fee.

## The solution

```solution
```

Why it's correct: by induction over the days, `hold` and `cash` are the best profits among all
plans that end the day holding a share or holding nothing. Every plan either did nothing today
(the old value) or made exactly the move that leads into the state, from the best plan in the
other state. The answer is `cash`, since ending the last day with an unsold share is never better
than not having bought it.

What to watch for:

- **Charge the fee once per trade.** Subtract it on the sell (as here) or on the buy
  (`hold = max(hold, cash - p - fee)`), but not both.
- **Update order.** `cash` reads the `hold` just updated, which allows buying and selling on the
  same day. That earns `-fee`, never more than keeping `cash`, so it's harmless. Using
  yesterday's `hold` instead gives the same answer.
- **The starting `hold`.** `-prices[0]` means "bought on day 0". Starting it at 0 would mean owning
  a share for free.

## Complexity

- **Time: O(n).** One pass with two updates per day.
- **Space: O(1).** Two numbers. The O(n²) table uses O(n), and the memoized recursion over
  `(day, holding)` uses O(n) with an `n`-deep stack.

## Pitfalls and variations

- **Greedy rules** such as "take every rise above the fee" fail, as shown. There *is* a greedy
  that works, but it's subtle: track a buy price, lowering it whenever the price drops below it.
  When a price exceeds it by more than the fee, bank the profit and set the buy price to
  `price - fee`, so that a later, higher sale extends the same trade instead of paying a second
  fee. The two-state DP is easier to get
  right and to explain.
- **Overflow.** The answer can reach about 1.25 × 10^9 (25,000 rises of almost 5 × 10^4 with no
  fee), which still fits a 32-bit integer, but not by much.
- **No fee** reduces to the sum of all rises.
- **A cooldown day after selling** instead of a fee: add a third state for "just sold", as in the
  [state machine](#/algo/learn/dynamic-programming/state-machines) example.
- **At most two trades**, or **at most `k`**: one `hold`/`cash` pair per trade, chained:
  [Stock III](#/algo/problem/a270_best_time_to_buy_and_sell_stock_iii) and
  [Stock IV](#/algo/problem/a271_best_time_to_buy_and_sell_stock_iv). The fee can be subtracted on
  each sale there too.
