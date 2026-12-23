**Hint 1.** Counting the nodes and then walking `n // 2` steps from the head works in two passes.
Can you find the middle in one?

**Hint 2.** Two runners start together, one twice as fast as the other. Where is the slow one
when the fast one finishes?

**Hint 3.** Move `slow` one node and `fast` two nodes per step, while `fast` and `fast.next` both
exist. When the loop stops, `slow` is the middle. See
[fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers).

**Hint 4.** Check the even case: for `[8, 3, 5, 7]`, `fast` goes 8, 5, then past the end, and
`slow` goes 8, 3, 5. That is the second central node, as required.
