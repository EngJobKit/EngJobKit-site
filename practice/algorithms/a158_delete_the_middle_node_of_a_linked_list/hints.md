**Hint 1.** Counting the nodes first, then walking to index `⌊n / 2⌋`, works in two passes. Can
you find the middle in one?

**Hint 2.** To unlink a node you need the node *before* it: `before.next = before.next.next`. So
the goal is to stop one node short of the middle.

**Hint 3.** Slow and fast pointers find the middle: when `fast` (two steps at a time) reaches the
end, `slow` (one step) is halfway. See
[fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers).

**Hint 4.** Start `slow` at a dummy node in front of the head and `fast` at the head, and loop
`while fast and fast.next`. `slow` then stops just before the middle, even for a one-node list,
where the dummy is the node before the head.
