**Hint 1.** The list is sorted, so all copies of a value sit next to each other in one run. A
node survives exactly when its run has length 1. How can you tell, standing at the start of a
run, whether it is longer than 1?

**Hint 2.** Compare `cur.val` with `cur.next.val`. If they're equal, the whole run must go: walk
`cur` forward until the value changes. If not, `cur` is a value that appears once.

**Hint 3.** The head itself may be deleted (`[7, 7, 7, 8, 9]`), so start with a dummy node in
front of `head`, and keep a `tail` pointer to the last node you've decided to keep.

**Hint 4.** After skipping a run, set `tail.next = cur`, but don't move `tail`: `cur` may start
another run of duplicates. Move `tail` only onto a node you know is unique.
