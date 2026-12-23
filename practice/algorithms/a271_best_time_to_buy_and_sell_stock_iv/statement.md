You are given an integer `k` and an array `prices`, where `prices[i]` is the price of a stock on
day `i`. You may make **at most `k`** trades. A trade buys one share on some day and sells it on
a later day, and you can hold only one share at a time, so each trade has to buy after the
previous one sells. Return the largest total profit. Making no trade at all is allowed, so the
answer is never negative.

**Example 1**

```
Input:  k = 2, prices = [4, 1, 5, 2, 9, 6, 7]
Output: 11
```

Buy at 1 and sell at 5 (profit 4), then buy at 2 and sell at 9 (profit 7).

```array
label: prices
values: 4 1 5 2 9 6 7
highlight: 1 2 3 4
caption: two trades: 1 → 5 and 2 → 9, for 4 + 7 = 11
```

**Example 2**

```
Input:  k = 3, prices = [4, 1, 5, 2, 9, 6, 7]
Output: 12
```

The same prices with a third trade allowed: add 6 → 7, for 4 + 7 + 1 = 12.

**Example 3**

```
Input:  k = 1000000000, prices = [3, 1, 4, 1, 5]
Output: 7
```

Five days leave room for at most two trades, so a billion is as good as unlimited: 1 → 4 and
1 → 5.

**Constraints**

- `1 <= k <= 10^9`
- `1 <= len(prices) <= 3000`
- `0 <= prices[i] <= 1000`
