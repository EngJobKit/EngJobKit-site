**Hint 1.** Without the cooldown, you'd just collect every rise from one day to the next. Example 2
shows why that breaks here: the day you'd buy back can be the cooldown day. Every day is now a
decision whose effect lasts more than a day.

**Hint 2.** Walk through the days and decide. What do you need to know on day `i` to choose? Only
whether you hold a share. Holding, you can sell (and then day `i + 1` is lost to the cooldown) or
wait. Not holding, you can buy or wait. So `best(i, holding)` is a recursion with two choices.

**Hint 3.** There are only `2n` different `(i, holding)` pairs, but the plain recursion revisits
them exponentially often. Memoize on the pair, or fill the values day by day.

**Hint 4.** Bottom-up, keep three numbers for the end of each day: the best profit while holding,
having just sold today, and resting (free to buy tomorrow). Each day:
`hold = max(hold, rest - p)`, `sold = hold + p`, `rest = max(rest, sold)`, all computed from the
previous day's values. The answer is `max(sold, rest)`.
