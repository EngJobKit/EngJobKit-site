**Hint 1.** Without a fee you'd take every rise. With a fee, each separate trade costs extra, so
sometimes it's better to hold through a dip and make one long trade. Whether to sell depends on
what comes later, which is the signal for dynamic programming rather than a simple greedy rule.

**Hint 2.** At the end of each day you are in one of two situations: holding a share, or holding
none. Keep the best profit so far for each, `hold` and `cash` (money spent on a share counts as
negative).

**Hint 3.** Each day, `hold` either stays (keep holding) or comes from `cash` by buying today:
`hold = max(hold, cash - p)`. And `cash` either stays or comes from `hold` by selling today and
paying the fee: `cash = max(cash, hold + p - fee)`.

**Hint 4.** Start with `cash = 0` and `hold = -prices[0]` (buy on the first day). The answer is
`cash` after the last day: ending with a share you never sold can't be better. One pass, O(1)
space.
