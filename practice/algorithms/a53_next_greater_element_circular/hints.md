**Hint 1.** Forget the circle first. In a plain list, scanning right from every element is O(n²).
When a large number arrives, which earlier numbers does it answer? Do any of those matter
afterwards?

**Hint 2.** Keep the positions that are still waiting for a greater number on a
[monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks). A new number answers, and
pops, every waiting one smaller than itself. What do the numbers left on the stack look like from
bottom to top?

**Hint 3.** After one pass, the positions still on the stack found nothing greater to their right.
Because of the circle, their answer may be at the start of the list. How could the same loop see
those numbers again?

**Hint 4.** Go round twice: loop `i` from 0 to `2n - 1` and read `nums[i % n]`. Pop and answer in
both rounds, but push only in the first, since each position needs only one answer. Start the
answers at `-1`: whatever is never popped has no greater number.
