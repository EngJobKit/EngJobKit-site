## Understand the problem

Each day you buy, sell or wait, holding at most one share, and a sale blocks buying on the next
day. We want the largest total profit, which is 0 if trading can't make money.

| `prices` | Answer | Best plan |
|---|---|---|
| `[2, 5, 1, 1, 4]` | 6 | buy 2, sell 5, cool down, buy 1, sell 4 |
| `[3, 1, 4, 2, 6]` | 5 | buy 1, sell 6: buying back at 2 would fall on the cooldown day |
| `[9, 7, 4]` | 0 | never trade |
| `[5]` | 0 | one day: nothing to sell |
| `[1, 4, 2, 7]` | 6 | hold through the dip; selling at 4 would make 3 |
| `[1, 5, 0, 3, 8]` | 9 | 1 to 5, cool down on the 0, then 3 to 8 |

Without the cooldown, the answer would be the sum of every day-to-day rise (buy before each rise,
sell after it). The last row shows why that fails here: the cheapest day, the 0, is exactly the
cooldown day after selling at 5. Choosing when to sell now changes which days you may buy on.

## Brute force: decide every day

Walk through the days. To decide what to do on day `i`, the only thing about the past that
matters is whether you hold a share:

- **Holding**: sell today (earn `prices[i]`, and day `i + 1` is lost to the cooldown, so continue
  from day `i + 2`), or wait.
- **Not holding**: buy today (pay `prices[i]`, continue holding), or wait.

```python
def best(i: int, holding: bool) -> int:  # the most profit from day i on
    if i >= len(prices):
        return 0  # no days left (a share still held is simply never sold)
    if holding:
        return max(best(i + 1, True), prices[i] + best(i + 2, False))  # wait, or sell
    return max(best(i + 1, False), best(i + 1, True) - prices[i])  # wait, or buy


answer = best(0, False)
```

Every call branches in two, and paths are up to `n` days long, so the work grows exponentially:
each extra day multiplies the number of calls by about 1.75. Thirty days already take over 50
million calls. They repeat a lot: here are the first levels for four days, where
`best(2, yes)` appears twice:

```mermaid
flowchart TD
  A["best(0, no)"] -->|wait| B["best(1, no)"]
  A -->|buy| C["best(1, yes)"]
  B -->|wait| D["best(2, no)"]
  B -->|buy| E["best(2, yes)"]
  C -->|wait| F["best(2, yes)"]
  C -->|sell| G["best(3, no)"]
  D -->|buy| H["best(3, yes)"]
  F -->|sell| I["best(4, no) = 0"]
  class F,I warn
```

## The key insight: the state is (day, holding)

The memo key is the pair `(i, holding)`
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)), and there are
only `2n` pairs. Storing each answer the first time turns the exponential recursion into **O(n)**
work. This is a state machine: a small mode (holding or not) added to the position, as in
[state machines](#/algo/learn/dynamic-programming/state-machines).

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        return self.best(prices, 0, False, {})

    def best(self, prices: list[int], i: int, holding: bool, memo: dict) -> int:
        if i >= len(prices):
            return 0
        if (i, holding) not in memo:
            if holding:
                result = max(
                    self.best(prices, i + 1, True, memo),
                    prices[i] + self.best(prices, i + 2, False, memo),
                )
            else:
                result = max(
                    self.best(prices, i + 1, False, memo),
                    self.best(prices, i + 1, True, memo) - prices[i],
                )
            memo[(i, holding)] = result
        return memo[(i, holding)]
```

The recursion goes up to `n` calls deep. That's fine for the 1,000 days in the tests, but for
5,000 days in the browser's Java or C++ a loop is safer.

## Bottom-up: three numbers per day

Turned around to run forwards, the same idea becomes three running values. At the end of each day
you are in exactly one of three states, and we keep the best profit so far for each:

- **hold**: you own a share;
- **sold**: you sold today, so tomorrow is a cooldown day;
- **rest**: you own nothing and may buy tomorrow.

```mermaid
flowchart LR
  R(["rest"]) -- "buy" --> H(["hold"]):::accent
  H -- "sell" --> S(["sold"]):::warn
  S -- "cooldown day" --> R
  R -- "wait" --> R
  H -- "wait" --> H
```

Each state takes the best of the arrows into it, from yesterday's values:

```
hold = max(hold, rest - p)    # keep holding, or buy from rest (never straight after a sale)
sold = hold + p               # sell yesterday's share
rest = max(rest, sold)        # keep resting, or yesterday's sale finished its cooldown
```

Before day 0 you're resting with 0 profit, and the other two states are impossible: minus
infinity, which never wins a `max`. Here is Example 1, `[2, 5, 1, 1, 4]`, filled day by day:

```grid
collabels: 0 1 2 3 4
rowlabels: price hold sold rest
2 5 1 1 4
-2 -2 _ _ _
-∞ 3 _ _ _
0 0 _ _ _
highlight: 2,1 1,0
caption: day 1: sell the share bought at 2 for 5, sold = -2 + 5 = 3
---
collabels: 0 1 2 3 4
rowlabels: price hold sold rest
2 5 1 1 4
-2 -2 -1 _ _
-∞ 3 -1 _ _
0 0 3 _ _
highlight: 3,2 2,1
caption: day 2 is the cooldown: rest = max(0, yesterday's sold 3) = 3
---
collabels: 0 1 2 3 4
rowlabels: price hold sold rest
2 5 1 1 4
-2 -2 -1 2 _
-∞ 3 -1 0 _
0 0 3 3 _
highlight: 1,3 3,2
caption: day 3: buy at 1 out of rest, hold = max(-1, 3 - 1) = 2
---
collabels: 0 1 2 3 4
rowlabels: price hold sold rest
2 5 1 1 4
-2 -2 -1 2 2
-∞ 3 -1 0 6
0 0 3 3 3
highlight: 2,4 1,3
caption: day 4: sell, sold = 2 + 4 = 6. The answer is max(sold, rest) = 6
```

Notice day 2: buying at 1 straight after the sale would give `hold = 3 - 1 = 2`, but `hold` on
day 2 reads `rest` from day 1, which is still 0, because the sale's money only reaches `rest` a
day later. That one-day delay *is* the cooldown.

## The solution

```solution
```

All three new values must be computed from the old ones. Python's tuple assignment does that in
one line; in Java or C++, compute three temporaries first. Updating `hold` and then using the new
`hold` for `sold` would let you buy and sell on the same day, which is harmless, but updating
`rest` before `hold` would let you buy on the cooldown day, which is wrong.

## Complexity

- **Time: O(n).** Three updates per day.
- **Space: O(1).** Three numbers. The memoized recursion uses O(n) for the memo and the call
  stack.

## Pitfalls and variations

- **Greedy rises.** Summing every rise ignores the cooldown: `[1, 5, 0, 3, 8]` would give
  4 + 3 + 5 = 12 instead of 9.
- **Starting values.** `hold` and `sold` must start at minus infinity (or a large negative number
  in Java and C++, small enough that adding a price can't overflow). Starting `hold` at 0 pretends
  you got a share for free.
- **The answer.** Return `max(sold, rest)`, not `hold`: a share still held at the end was paid for
  and never sold.
- **Unlimited trades with no cooldown**: two states, `hold` and `free`, or just add up the rises.
- **A fee per trade instead of a cooldown**: two states, with `free = max(free, hold + p - fee)`
  and `hold = max(hold, free - p)`; no delay is needed.
- **A cooldown of `k` days**: `rest` now reads the `sold` value from `k` days earlier, so keep the
  last `k` values of `sold` in a small queue.
- **At most `k` transactions**: add the number of trades used to the state, `hold[j]` and
  `free[j]` for `j = 0..k`: O(n × k).
- **A single trade** is [Best Time to Buy and Sell Stock](#/algo/problem/a03_best_time_to_buy_and_sell_stock):
  track the lowest price so far.
