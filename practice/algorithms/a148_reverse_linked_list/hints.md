**Hint 1.** Copying the values into an array and writing them back in reverse works, but it uses
O(n) extra memory. The nodes are all there already; only their arrows point the wrong way. What
should each node's `next` become?

**Hint 2.** Each node should point at the node that came *before* it. Walking forwards, you can
remember the previous node as you go.

**Hint 3.** Keep three names: `prev` (the part already reversed), `cur` (the node to flip) and
`nxt`. Save `nxt = cur.next` *before* you set `cur.next = prev`, or the rest of the list is lost.

**Hint 4.** When `cur` runs off the end, `prev` is the old tail, which is the new head: return
it. Recursively: reverse everything after `head`, then make `head.next` point back at `head`
and set `head.next = None`.
