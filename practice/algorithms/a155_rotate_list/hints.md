**Hint 1.** Rotating one place at a time means walking to the end of the list for each step, and
`k` can be two billion. Rotate a list of length 3 by 3: what do you get? What does that say
about large `k`?

**Hint 2.** Only `k mod n` matters, where `n` is the length. So you need the length first, and
the same pass can also find the last node.

**Hint 3.** After rotating right by `k` (with `k < n`), the last `k` nodes are at the front in
their original order, followed by the first `n - k`. The result is the same list cut into two
pieces whose order is swapped.

**Hint 4.** The new tail is node number `n - k` from the front, and the node after it is the new
head. Three pointer changes do the rotation: the old tail points at the old head, the new tail
points at `None`, and you return the new head. Watch out for the empty list and for
`k mod n == 0`.
