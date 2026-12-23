**Hint 1.** Ignoring the BST rule, you could collect every value, sort them and take the one at
index `k - 1`. What order does a BST already keep its values in, and which traversal reads them
out in that order?

**Hint 2.** An in-order traversal (left subtree, node, right subtree) of a BST visits the values
from smallest to largest. The `k`-th node it visits is the answer.

**Hint 3.** Collecting the whole traversal into a list works, but you only need the first `k`
values. Stop as soon as you have counted `k` nodes.

**Hint 4.** Write the in-order walk with an explicit stack: push nodes while going left, pop one
(it is the next smallest), count it, then move to its right child and go left again. Return when
the count reaches `k`. That is O(h + k) time and O(h) space.
