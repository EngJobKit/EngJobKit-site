## Understand the problem

Today's span counts back from today over every day priced at most today's price, and stops at the
first day priced **higher**, or at the start of the history. So the span is the distance back to
the nearest higher price: the "previous greater element", asked one day at a time.

Example 1:

| Day | Price | Counting back | Span |
|---|---|---|---|
| 0 | 30 | nothing before it | 1 |
| 1 | 25 | 30 is higher | 1 |
| 2 | 28 | 25, then 30 is higher | 2 |
| 3 | 28 | 28, 25, then 30 is higher | 3 |
| 4 | 40 | 28, 28, 25, 30, then the start | 5 |
| 5 | 21 | 40 is higher | 1 |
| 6 | 35 | 21, then 40 is higher | 2 |

Cases worth saying out loud:

- **Equal prices count** ("at most"): Example 2's last day passes both earlier 12s.
- **Falling prices** give spans of 1, 1, 1, ...
- **Rising or flat prices** give 1, 2, 3, ...: the span grows with the history.

## Brute force: count back every day

Keep every price, and walk back from today until a higher one:

```python
def next(self, price: int) -> int:
    self.prices.append(price)
    span = 0
    for p in reversed(self.prices):
        if p > price:
            break
        span += 1
    return span
```

Each call is O(n), and rising or flat prices make it walk the whole history every day: O(n²) for
n days. 10,000 days of one price is 50 million steps.

## The key insight: a lower day is never needed again

Look at day 3 in Example 1, priced 28. Days 1 and 2 (25 and 28) are at most 28. Could either of
them ever stop a later span? A later day counting back reaches day 3 first. If day 3 doesn't stop
it, the later price is at least 28, so 25 and the other 28 won't stop it either. Days 1 and 2 can
only ever be counted as part of a run, never end one.

So fold them into day 3: forget them, and remember that day 3 stands for 3 days (its span).
After this, the days we keep have **strictly falling** prices from oldest to newest, because any
day at or below a newer one has been folded away. That is a
[monotonic stack](#/algo/learn/patterns/monotonic-stacks), with `(price, span)` on each entry.

Example 1, with each entry written as price:span:

```array
label: stack
direction: vertical
values: 30:1 25:1
pointers: top=1
caption: days 0 and 1: 25 < 30, so both stay. Spans 1 and 1
---
label: stack
direction: vertical
values: 30:1 28:2
pointers: top=1
highlight: 1
caption: day 2, price 28: pop 25:1, span 1 + 1 = 2
---
label: stack
direction: vertical
values: 30:1 28:3
pointers: top=1
highlight: 1
caption: day 3, price 28: pop 28:2 (equal counts), span 1 + 2 = 3
```

```array
label: stack
direction: vertical
values: 40:5
pointers: top=0
highlight: 0
caption: day 4, price 40: pop 28:3 and 30:1, span 1 + 3 + 1 = 5
---
label: stack
direction: vertical
values: 40:5 21:1
pointers: top=1
caption: day 5, price 21: 40 is higher, so nothing is popped. Span 1
---
label: stack
direction: vertical
values: 40:5 35:2
pointers: top=1
highlight: 1
caption: day 6, price 35: pop 21:1, then 40 stops it. Span 2
```

## The solution

```solution
```

**Why it works.** Each entry's span counts the days from just after the entry below it up to the
entry's own day: exactly the days it absorbed. When today pops entries priced at most today, the
spans it adds cover a run of days ending yesterday, all at most today's price (each entry is the
highest of the days it absorbed). The entry left on top is higher than today, so it is where the
count stops.

**What to watch for.** Pop on `<=`, not `<`: equal prices are inside the span. And add the popped
entry's span, not 1: it may stand for many days.

## Complexity

| Method | Time | Why |
|---|---|---|
| `next` | O(1) amortized | each day is pushed once and popped at most once |

One call can pop many entries, like day 4 above, but n calls pop at most n entries in total: the
[amortized](#/algo/learn/complexity/amortized-analysis) argument every monotonic stack uses.
**Space: O(n)** in the worst case: falling prices never pop anything.

## Pitfalls and variations

- **Popping on `<`.** Then equal prices stop the span, and Example 2 returns 1, 1, 1, 2 instead of
  1, 2, 1, 4.
- **Adding 1 per pop** instead of the popped span. It undercounts as soon as a popped day had
  absorbed others: day 4 would get 3 instead of 5.
- **Indices instead of spans.** Store `(price, day index)` and keep a day counter: the span is
  `today - index of the top` after popping, or `today + 1` if the stack is empty. Same algorithm,
  and handy when the question asks for the day itself.

**Related problems.** Day by day, this finds the previous greater element. The same stack, run
over a whole array, finds the next greater element
([Next Greater Element in a Circular Array](#/algo/problem/a53_next_greater_element_circular)),
the days until a warmer temperature, or how far each bar of a histogram can stretch
([Largest Rectangle in Histogram](#/algo/problem/a54_largest_rectangle_in_histogram)).
