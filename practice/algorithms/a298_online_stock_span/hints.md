**Hint 1.** Counting back from today until a higher price is correct, but on days of rising or
equal prices it walks over the whole history every time: O(n) per call. Which earlier days can
never stop a later span?

**Hint 2.** Suppose an earlier day's price is at most today's. For any later day, counting back
reaches today first, and today is at least as high. So if today doesn't stop the count, that
earlier day won't either. It is never needed again on its own.

**Hint 3.** Throw such days away, but keep how many days each one stood for. The days that remain
have strictly falling prices, newest last: a
[monotonic stack](#/algo/learn/patterns/monotonic-stacks) of `(price, span)` pairs.

**Hint 4.** In `next(price)`, start with `span = 1`, pop every pair whose price is at most
`price` and add its span, then push `(price, span)` and return the span. Each day is pushed once
and popped at most once, so each call is O(1) amortized.
