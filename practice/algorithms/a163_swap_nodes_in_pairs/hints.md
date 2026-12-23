**Hint 1.** Swapping one pair changes three links: the link into the pair, the link between the
two nodes, and the link out of the pair. Draw them before writing any code.

**Hint 2.** The first pair has no node before it, and it changes the head. Put a dummy node in
front of the head so every pair has a node before it, and return `dummy.next`. See
[dummy heads](#/algo/learn/patterns/dummy-heads-and-merging).

**Hint 3.** With `prev` the node before the pair, `first = prev.next` and `second = first.next`:
set `first.next = second.next`, then `second.next = first`, then `prev.next = second`.

**Hint 4.** After the swap, `first` is the second node of the pair, so it is the node before the
next pair: move `prev` to `first`. Stop when fewer than two nodes remain after `prev`.
