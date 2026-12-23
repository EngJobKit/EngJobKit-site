**Hint 1.** Searching every node works, but it ignores the one thing this tree promises. Compare
`val` with the root's value: if `val` is smaller, can it be anywhere in the right subtree?

**Hint 2.** It can't: every value on the right is larger than the root. So after one comparison
you can throw away a whole subtree and continue in the other, exactly like
[binary search](#/algo/learn/patterns/binary-search) halving a sorted array.

**Hint 3.** That gives a short loop: `while node and node.val != val`, step to `node.left` if `val`
is smaller, otherwise to `node.right`. Return `node` when the loop ends. It is the matching node,
or `None` if the walk fell off the bottom.

**Hint 4.** Return the node itself, not its value or a copy. The walk visits one node per level,
so it costs O(h) for a tree of height h: O(log n) when the tree is balanced, O(n) for a stick.
