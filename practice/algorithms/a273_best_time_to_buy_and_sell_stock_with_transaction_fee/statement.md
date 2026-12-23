You are given an array `prices`, where `prices[i]` is the price of a stock on day `i`, and a
`fee`. You may make as many trades as you like. A trade buys one share on some day and sells it
on a later day, and you can hold only one share at a time, so each trade has to buy after the
previous one sells. Every trade costs `fee` once (charge it when you sell). Return the largest
total profit after fees. Making no trade at all is allowed, so the answer is never negative.

**Example 1**

```
Input:  prices = [1, 6, 4, 9, 2, 8], fee = 3
Output: 8
```

Buy at 1 and sell at 9 (9 - 1 - 3 = 5), then buy at 2 and sell at 8 (8 - 2 - 3 = 3). Selling at 6
and buying back at 4 would gain 2 more in price but cost a second fee of 3, so it isn't worth it.
The fall from 9 to 2 is deep enough to be worth a second fee.

```array
label: prices
values: 1 6 4 9 2 8
highlight: 0 3 4 5
caption: two trades: 1 → 9 and 2 → 8, for 5 + 3 = 8 after fees
```

**Example 2**

```
Input:  prices = [1, 6, 4, 9, 2, 8], fee = 0
Output: 16
```

With no fee, take every rise: 5 + 5 + 6 = 16.

**Example 3**

```
Input:  prices = [4, 6, 5, 7], fee = 4
Output: 0
```

The best trade, 4 to 7, gains 3, less than the fee. Don't trade.

**Constraints**

- `1 <= len(prices) <= 5 × 10^4`
- `1 <= prices[i] < 5 × 10^4`
- `0 <= fee < 5 × 10^4`
