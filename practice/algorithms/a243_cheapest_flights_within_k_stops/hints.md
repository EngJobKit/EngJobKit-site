**Hint 1.** Turn "at most `k` stops" into "at most `k + 1` flights". Without that limit this is a
plain cheapest-path problem. In Example 1, why does the cheapest path overall give the wrong
answer?

**Hint 2.** Ask a smaller question: what is the cheapest price to reach each city using at most one
flight? From those prices, can you get the cheapest using at most two flights?

**Hint 3.** If `cost[c]` is the cheapest price to reach `c` with at most `t` flights, then with at
most `t + 1` flights a city `b` costs the smaller of `cost[b]` and `cost[a] + price` over every
flight `a → b`. Repeat this round `k + 1` times, starting from `cost[src] = 0`. This is the
Bellman-Ford algorithm, stopped early.

**Hint 4.** Within one round, read the prices from the previous round and write into a copy. If
you update `cost` in place, a round can chain two flights (`0 → 1`, then `1 → 2` with the price
just found) and the answer quietly uses more flights than allowed.
