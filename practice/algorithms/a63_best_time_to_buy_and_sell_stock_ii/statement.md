You are given an array `prices`, where `prices[i]` is the price of a stock on day `i`. You may
make as many trades as you like, but you can hold at most one share at a time: buy one share,
then sell it on the same day or a later day before buying again. Return the largest total profit
you can make.

**Example 1**

```
Input:  prices = [3, 8, 2, 6, 7]
Output: 10
```

Buy at 3 and sell at 8 (profit 5), then buy at 2 and sell at 7 (profit 5).

```array
label: prices
values: 3 8 2 6 7
highlight: 0 1 2 4
caption: two trades: 3 to 8, then 2 to 7
```

**Example 2**

```
Input:  prices = [2, 4, 6, 9]
Output: 7
```

One trade from 2 to 9 earns 7. Selling and buying back on every day earns 2 + 2 + 3, also 7.

**Example 3**

```
Input:  prices = [9, 7, 7, 2]
Output: 0
```

The price never rises, so the best plan is not to trade.

**Constraints**

- `1 <= len(prices) <= 10^5`
- `0 <= prices[i] <= 10^4`
