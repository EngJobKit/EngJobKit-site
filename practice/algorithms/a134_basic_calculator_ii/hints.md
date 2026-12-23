**Hint 1.** Because `*` and `/` bind tighter, the expression is a sum of **terms** separated by `+`
and `-`, and each term is a run of numbers joined by `*` and `/`. In `8 - 9 / 2 * 3` the terms are
`8` and `-(9 / 2 * 3)`. How would you evaluate the terms one at a time, from left to right?

**Hint 2.** Read a number, then look at the operator that came *before* it. After `+` or `-`, the
number starts a new term (with that sign). After `*` or `/`, it changes the term that is still
open. Keep the terms on a [stack](#/algo/learn/data-structures/stacks-and-queues), and the answer
is their sum.

**Hint 3.** You only ever touch the top of that stack, and everything under it is just waiting to be
added. So keep two numbers instead: the sum of the finished terms, and the current term. That's O(1)
space.

**Hint 4.** Watch the division when the current term is negative. The term in `8 - 9 / 2` is -9
before the division, and -9 / 2 must be -4 (drop the fraction), but Python's `//` rounds down to -5.
Divide the absolute value and put the sign back.
