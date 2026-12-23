**Hint 1.** Without parentheses, the expression is just a sum of signed numbers: `7 - 3 + 2` is
`(+7) + (-3) + (+2)`. One pass that keeps a running total, the sign in front of the current number
and the digits read so far handles it. When is a number finished?

**Hint 2.** To the expression around it, a parenthesized group is just one more signed term. But
you meet the group's contents before you know its value. What do you need to remember about the
outside when you hit `(`, so that you can carry on after the matching `)`?

**Hint 3.** On `(`, push the running total and the sign in front of the group, then start a fresh
total. On `)`, finish the inner total and fold it back in: `outer_total + sign * inner_total`.
Groups inside groups simply push more. This is a
[stack](#/algo/learn/patterns/stacks-and-monotonic-stacks): the group that opened last closes
first.

**Hint 4.** A unary minus needs no special case: at the start of `s` or after `(`, the running
total is 0, so `-(...)` reads as `0 - (...)`. Remember to add the last number after the loop, and
to skip spaces without resetting anything.
