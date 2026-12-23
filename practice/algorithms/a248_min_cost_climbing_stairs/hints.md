**Hint 1.** "Always step to the cheaper of the next two stairs" looks sensible, but try it on
`[1, 2, 100, 1, 100]`. A cheap stair now can force an expensive one later, so you need to compare
whole routes, not single steps.

**Hint 2.** Think about the last move onto stair `i`: it came from stair `i - 1` or stair `i - 2`,
and you paid that stair's fee on the way. If `reach(i)` is the least you pay to arrive at stair
`i`, then `reach(i) = min(reach(i - 1) + cost[i - 1], reach(i - 2) + cost[i - 2])`.

**Hint 3.** Beginning on stair 0 or stair 1 is free, so `reach(0) = reach(1) = 0`, and the
answer is `reach(len(cost))`, the top. The plain recursion recomputes the same stairs over and
over; there are only `len(cost) + 1` different questions, so memoize or fill them in order.

**Hint 4.** Each value needs only the two before it. Keep two variables and slide them up the
staircase: O(n) time and O(1) space.
