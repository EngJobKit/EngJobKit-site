You are given an `amount` of money and an array `coins` of different coin values, with an
unlimited supply of each. Return the number of different combinations of coins that add up to
exactly `amount`, or `0` if there are none.

The order of the coins doesn't matter: `1 + 2` and `2 + 1` are the same combination.

**Example 1**

```
Input:  amount = 6, coins = [1, 2, 3]
Output: 7
```

The seven combinations:

```
3 + 3          3 + 2 + 1      3 + 1 + 1 + 1
2 + 2 + 2      2 + 2 + 1 + 1  2 + 1 + 1 + 1 + 1
1 + 1 + 1 + 1 + 1 + 1
```

**Example 2**

```
Input:  amount = 7, coins = [2, 4]
Output: 0
```

Every combination of even coins adds up to an even amount.

**Example 3**

```
Input:  amount = 0, coins = [5]
Output: 1
```

Paying nothing takes no coins, and that empty combination counts as one way.

**Constraints**

- `1 <= len(coins) <= 300`
- `1 <= coins[i] <= 5000`, and the values are all different
- `0 <= amount <= 5000`
- The answer fits in a 32-bit signed integer.
