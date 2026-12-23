**Hint 1.** You already know how to reverse a whole list in place. Here you do that to one group
of `k` nodes at a time. The hard part isn't the reversal; it's reconnecting each reversed group
to what comes before and after it.

**Hint 2.** Before reversing a group, check that it is complete by walking exactly `k` nodes
ahead. Don't count the whole rest of the list each time: that makes the solution O(n²/k).

**Hint 3.** For each group, name four nodes: `before` (the node just before the group), `first`
(its first node, which becomes its last), `kth` (its last node, which becomes its first) and
`after` (the node just after it). A dummy node in front of `head` gives the first group a
`before` too.

**Hint 4.** Reverse the group with `prev` starting at `after` instead of `None`: then `first`
ends up pointing at `after` by itself. Finish with `before.next = kth`, and move on with
`before = first`.
