## Understand the problem

This is [Best Time to Buy and Sell Stock](#/algo/problem/a03_best_time_to_buy_and_sell_stock)
with up to two trades instead of one. The trades can't overlap: we hold at most one share, so the
second buy comes after the first sell (on the same day is harmless, as we'll see). Zero, one or
two trades are all allowed.

| `prices` | Answer | Best plan |
|---|---|---|
| `[2, 6, 1, 3, 2, 8]` | 11 | 2 → 6 and 1 → 8 |
| `[3, 5, 9, 12]` | 9 | one trade, 3 → 12; splitting it can't earn more |
| `[9, 7, 7, 4, 1]` | 0 | don't trade |
| `[1, 7, 2, 8]` | 12 | 1 → 7 and 2 → 8; the best single trade, 1 → 8, isn't part of it |
| `[1, 4, 2, 9, 3, 6]` | 11 | 1 → 9 and 3 → 6: the first two rises merge into one trade |
| `[5]` | 0 | one day: no trade possible |

The last two rows rule out two shortcuts. "Take the best single trade, then the best trade in
what's left" fails on `[1, 7, 2, 8]`: after 1 → 8 nothing is left, for 7 instead of 12. And "take
the two biggest rises" fails on `[1, 4, 2, 9, 3, 6]`: the rises are 3, 7 and 3, so it gets 10, but
one trade from 1 to 9 spans the first two rises and earns 8, plus 3 → 6, for 11.

## Brute force: try every split day

Since the trades don't overlap, some day `k` separates them: the first trade happens within days
`0..k - 1` and the second within days `k..n - 1`. For each split, run the one-trade algorithm on
each side and add the results:

```python
def best_one_trade(days: list[int]) -> int:
    lowest, best = float("inf"), 0
    for p in days:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best


answer = max(
    best_one_trade(prices[:k]) + best_one_trade(prices[k:]) for k in range(len(prices) + 1)
)
```

The split at `k = 0` (or `k = n`) puts everything on one side, which covers plans with one trade
or none. That's `n + 1` splits of O(n) each: **O(n²)**. With 10^5 days it's 10^10 steps. Trying
every pair of trades directly is worse still, O(n⁴).

## The key insight, part 1: best trade before and after every day

Each split recomputes almost the same thing as the split before it. Instead, compute all the
left sides in one pass and all the right sides in another:

- `left[i]` = the best single trade within days `0..i`. Walking left to right with the running
  lowest price ([running state](#/algo/learn/patterns/running-state-in-one-pass)) gives every
  `left[i]` at once.
- `right[i]` = the best single trade within days `i..n - 1`. Walking right to left with the
  running *highest* price gives every `right[i]`.

Then the best plan whose first trade ends by day `i` and whose second starts on day `i` or later
is `left[i] + right[i]`, and the answer is the largest one. It's the same two-sweep idea as
[products from both sides](#/algo/learn/patterns/prefix-sums-and-products). For Example 1:

```array
label: prices
values: 2 6 1 3 2 8
---
label: left
values: 0 4 4 4 4 7
caption: best trade within days 0..i: 2 → 6 from day 1, 1 → 8 on day 5
---
label: right
values: 7 7 7 6 6 0
caption: best trade within days i..5: 1 → 8 while day 2 is included
---
label: total
values: 7 11 11 10 10 7
highlight: 1 2
caption: left + right: 11, selling 2 → 6 by day 1 and buying at 1 on day 2
```

Two passes and a third to add: **O(n) time**, O(n) space. That's already a good interview
answer. Its weakness is that it's built around exactly two trades and doesn't extend to three.

## The key insight, part 2: four running states

Think of the plan as a sequence of steps: buy, sell, buy, sell. At the end of each day, someone
following the best plan so far has finished some number of those steps. Keep one number per step:
the best profit (counting money spent as negative) of anyone who has finished that step by today.

```mermaid
flowchart LR
  S(["start<br/>0"]) -- "buy: -p" --> B1(["buy1"]):::accent
  B1 -- "sell: +p" --> S1(["sell1"]):::good
  S1 -- "buy: -p" --> B2(["buy2"]):::accent
  B2 -- "sell: +p" --> S2(["sell2"]):::good
```

Each day, every state either stays as it was (do nothing today) or is entered from the state
before it with today's trade:

```
buy1  = max(buy1,  -p)          # buy the first share today
sell1 = max(sell1, buy1 + p)    # sell it today
buy2  = max(buy2,  sell1 - p)   # buy the second share, carrying the first profit
sell2 = max(sell2, buy2 + p)    # sell it today
```

This is the [state machine](#/algo/learn/dynamic-programming/state-machines) form of a DP: the
memo key is "which day, and how far into the plan", and since each day only reads the day before,
four variables replace the whole table
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)). For Example 1:

```grid
collabels: 2 6 1 3 2 8
rowlabels: buy1 sell1 buy2 sell2
-2 -2 -1 -1 -1 -1
0 4 4 4 4 7
-2 -2 3 3 3 3
0 4 4 6 6 11
highlight: 1,1 2,2 3,5
caption: sell 2 → 6 (4), buy at 1 keeping 3, sell at 8: 3 + 8 = 11
```

Read the highlighted cells left to right: on day 1 `sell1` reaches 4 (bought at 2, sold at 6); on
day 2 `buy2` becomes 4 - 1 = 3 (bought the second share at 1); on day 5 `sell2` becomes
3 + 8 = 11.

## The solution

```solution
```

Why it's correct: by induction over the days, each variable holds the best profit among all
plans that have completed exactly its steps by the end of today. Doing nothing keeps yesterday's
best, and finishing the step today must come from the previous step's best. `sell2` is at least
`sell1` and at least 0, so it also covers one trade and no trade.

What to watch for:

- **Updating in place.** `sell1` reads the `buy1` just updated today, which means "buy and sell on
  the same day". That earns exactly 0, so it never invents profit; it only lets plans with fewer
  trades flow into the later states. You can also compute all four from yesterday's values; the
  answer is the same.
- **Starting values.** The holding states start at minus infinity ("impossible yet"), the selling
  states at 0. Starting `buy1` at 0 would mean owning a share that cost nothing.
- **Plans with fewer trades** need no special case: `sell2 >= sell1 >= 0` at every step, because
  a same-day buy and sell can pad out any plan.

## Complexity

- **Time: O(n).** One pass, four updates per day: 400,000 updates for 10^5 days.
- **Space: O(1).** Four numbers. The left/right version uses O(n) for its two arrays.

## Pitfalls and variations

- **Greedy plans** (best trade first, or the two largest rises) fail, as the table above shows.
- **Same-day sell and buy.** Allowed by the states, and harmless: selling and rebuying at the same
  price is the same as holding.
- **Overflow** isn't a concern at these sizes: the answer is at most 2 × 10^5. In Java and C++,
  don't add a price to `Integer.MIN_VALUE` as "minus infinity"; start below any real value but
  far from the limit.
- **At most `k` trades**: the same chain of states, `2k` long, as arrays `buy[t]` and `sell[t]`.
  That's [Best Time to Buy and Sell Stock IV](#/algo/problem/a271_best_time_to_buy_and_sell_stock_iv),
  O(n × k).
- **Unlimited trades**: add up every positive day-to-day change. With a **fee per trade**, the two
  states hold and cash are enough:
  [with transaction fee](#/algo/problem/a273_best_time_to_buy_and_sell_stock_with_transaction_fee).
- **A cooldown day after each sale** adds a third state, as in the
  [state machine](#/algo/learn/dynamic-programming/state-machines) example.
- **Return the trades**: the left/right version makes this easy. Remember where each `left[i]` and
  `right[i]` bought and sold, and report the split with the largest total.
