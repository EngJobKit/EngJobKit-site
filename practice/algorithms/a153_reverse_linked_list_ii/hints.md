**Hint 1.** Reversing the stretch itself is the Reverse Linked List loop run for
`right - left + 1` nodes. What else changes? Which pointers outside the stretch must be updated
afterwards?

**Hint 2.** Two links cross the boundary: the node just before the stretch must point at its new
first node, and the stretch's new last node must point at the node just after it. Keep hold of
the node before the stretch and of the stretch's first node before you start reversing.

**Hint 3.** When `left = 1` there is no node before the stretch, and the head changes. Put a
dummy node in front of `head`: then there always is one, and the answer is `dummy.next`.

**Hint 4.** Walk `before` `left - 1` steps from the dummy. Reverse `right - left + 1` nodes from
`first = before.next` with the usual `prev`/`cur` loop. Afterwards `prev` is the stretch's new
first node and `cur` the node after it: set `before.next = prev` and `first.next = cur`.
