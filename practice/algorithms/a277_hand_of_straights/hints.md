**Hint 1.** If `len(hand)` isn't a multiple of `groupSize`, the answer is `False` straight away.
Otherwise, look at the smallest card in the hand. Which groups could it belong to?

**Hint 2.** Nothing in the hand is smaller, so the smallest card `x` has to be the lowest card of
its group. That group is forced: exactly `x, x + 1, ..., x + groupSize - 1`. There is no choice
to get wrong.

**Hint 3.** Take that group out and repeat with the new smallest card. Doing it on a list (find
the minimum, remove each card) is O(n²). What lets you take a card out in O(1)?

**Hint 4.** Count the cards with a hash map and visit the distinct numbers in increasing order.
If number `x` still has `c` copies left, `c` groups must start at `x`: each of `x` to
`x + groupSize - 1` needs at least `c` copies, so subtract `c` from each, or return `False`.
