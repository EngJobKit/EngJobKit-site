**Hint 1.** With `k = 2` this is [Best Time to Buy and Sell Stock III](#/algo/problem/a270_best_time_to_buy_and_sell_stock_iii).
Its four running values, best profit after the first buy, first sell, second buy and second sell,
generalize to `2k` values: `buy[t]` and `sell[t]` for `t = 1..k`.

**Hint 2.** Each day, for `t = 1..k`: `buy[t] = max(buy[t], sell[t - 1] - p)` and
`sell[t] = max(sell[t], buy[t] + p)`, with `sell[0] = 0`. The answer is `sell[k]`. That's
O(n × k) time.

**Hint 3.** If you think of it as a table `best[t][i]` and, for each sell day `i`, try every buy
day `j < i`, you get O(k × n²). The inner maximum, of `best[t - 1][j] - prices[j]` over `j < i`,
only gains one new candidate per day: keep it as a running maximum. That running maximum is
`buy[t]`.

**Hint 4.** `k` can be a billion, far too many arrays to allocate. A trade needs two different
days, so no plan uses more than `len(prices) // 2` trades. When `k` is at least that, the limit
doesn't bind: add up every rise from one day to the next.
