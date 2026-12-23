`prices[i]` is the price of one share of a stock on day `i`. You may trade as often as you like,
under three rules:

- You hold at most one share at a time: buy one, then sell it before buying again.
- You can't sell before you buy, and each day you do at most one thing: buy, sell or wait.
- The day after you sell is a cooldown day: you can't buy on it.

Return the largest total profit you can make. If no trade makes money, return `0`.

**Example 1**

```
Input:  prices = [2, 5, 1, 1, 4]
Output: 6
```

Buy on day 0 at 2 and sell on day 1 at 5 (+3). Day 2 is the cooldown. Buy on day 3 at 1 and sell
on day 4 at 4 (+3).

```array
label: prices
values: 2 5 1 1 4
highlight: 0 1 3 4
dim: 2
caption: buy 0, sell 1, cool down on day 2, buy 3, sell 4
```

**Example 2**

```
Input:  prices = [3, 1, 4, 2, 6]
Output: 5
```

Selling at 4 and buying back at 2 would make 7, but the 2 is on the cooldown day. The best is to
buy at 1 and sell at 6.

**Example 3**

```
Input:  prices = [9, 7, 4]
Output: 0
```

The price only falls, so the best plan is not to trade.

**Constraints**

- `1 <= len(prices) <= 5000`
- `0 <= prices[i] <= 1000`
