A stock's closing price arrives once a day, and for each day you must report its **span**: the
number of consecutive days, ending with today and counting back, on which the price was at most
today's price. Today always counts, so the span is at least 1. Write the class `StockSpanner`:

- `StockSpanner()` starts with no prices.
- `next(price)` takes today's price and returns today's span.

**Example 1**

```
StockSpanner()
next(30)   → 1
next(25)   → 1
next(28)   → 2
next(28)   → 3
next(40)   → 5
next(21)   → 1
next(35)   → 2
```

On the day of 40, counting back reaches 28, 28, 25 and 30, all at most 40, and then runs out of
days: a span of 5. On the day of 35, counting back passes 21 and stops at 40, which is higher.

```array
label: price
values: 30 25 28 28 40 21 35
highlight: 0..4
caption: the day of 40 (day 4): days 0 to 4 are all at most 40, a span of 5
```

**Example 2**

```
StockSpanner()
next(12)   → 1
next(12)   → 2
next(9)    → 1
next(12)   → 4
```

Equal prices count: on the last day, 9 and both earlier 12s are all at most 12.

**Constraints**

- `1 <= price <= 10^5`
- At most 10^4 calls to `next`.
