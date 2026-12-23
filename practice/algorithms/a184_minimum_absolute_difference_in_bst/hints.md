**Hint 1.** If the values were in a sorted list, where would the closest pair be? Do you need to
compare every value with every other one?

**Hint 2.** You don't have to sort anything yourself. Which traversal of a binary search tree
visits its values in increasing order?

**Hint 3.** During an in-order walk (left subtree, node, right subtree), remember the value visited
just before the current one. The answer is the smallest `node.val - prev` seen along the way.

**Hint 4.** Start `prev` as `None` (or -1, since values are non-negative) and test it with
`is None`, not `if not prev`: a previous value of 0 is real. One walk is O(n) time and O(h) extra
space, with no list of values at all.
