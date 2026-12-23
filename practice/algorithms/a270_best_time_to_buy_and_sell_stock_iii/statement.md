You are given an array `prices`, where `prices[i]` is the price of a stock on day `i`. You may
make **at most two** trades. A trade buys one share on some day and sells it on a later day, and
you can hold only one share at a time, so the second trade has to buy after the first one sells.
Return the largest total profit. Making no trade at all is allowed, so the answer is never
negative.

**Example 1**

```
Input:  prices = [2, 6, 1, 3, 2, 8]
Output: 11
```

Buy at 2 and sell at 6 (profit 4), then buy at 1 and sell at 8 (profit 7). The best single trade,
1 to 8, makes only 7.

```array
label: prices
values: 2 6 1 3 2 8
highlight: 0 1 2 5
caption: two trades: 2 → 6 and 1 → 8, for 4 + 7 = 11
```

**Example 2**

```
Input:  prices = [3, 5, 9, 12]
Output: 9
```

The price only rises, so one trade from 3 to 12 is best. Splitting it into two trades earns the
same 9, never more.

**Example 3**

```
Input:  prices = [9, 7, 7, 4, 1]
Output: 0
```

The price never rises, so every trade loses money. Don't trade.

**Constraints**

- `1 <= len(prices) <= 10^5`
- `0 <= prices[i] <= 10^5`
