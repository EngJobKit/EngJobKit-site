**Hint 1.** The two trades don't overlap, so some day separates them: the first trade ends by that
day and the second starts on it or later. Trying every split day with the one-trade algorithm on
each side works, but it is O(n²).

**Hint 2.** Compute the best single trade within days `0..i` for every `i` in one pass from the
left (the running minimum trick), and the best single trade within days `i..n-1` in one pass from
the right (a running maximum). Then the answer is the largest `left[i] + right[i]`.

**Hint 3.** To do it in one pass and O(1) space, track four running values: the best profit so far
after the first buy, after the first sell, after the second buy and after the second sell. A buy
subtracts today's price, a sell adds it.

**Hint 4.** Each day, update them in order: `buy1 = max(buy1, -p)`, `sell1 = max(sell1, buy1 + p)`,
`buy2 = max(buy2, sell1 - p)`, `sell2 = max(sell2, buy2 + p)`. The answer is `sell2`: a plan
with fewer trades is covered too, because buying and selling on the same day adds 0.
