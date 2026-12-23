**Hint 1.** Checking each node against its two children is not enough. Example 2 passes every
parent-child check and is still invalid. What does a node's value have to respect besides its
parent?

**Hint 2.** Every ancestor puts a limit on a node: going left below an ancestor caps the value
from above, going right sets a floor. Together, the ancestors leave each node an open interval
`(low, high)` its value must fall strictly inside.

**Hint 3.** Pass that interval down as you recurse. The root's is unbounded; the left child of a
node with value `v` inherits the node's `low` and gets `high = v`; the right child gets `low = v`
and keeps `high`. Return `False` the moment a value falls outside.

**Hint 4.** Another view: a tree is a valid BST exactly when its in-order traversal (left, node,
right) is strictly increasing, so compare each value with the previous one. Either way, watch the
extremes: values reach `-2^31` and `2^31 - 1`, so those can't serve as "no bound". Use
`None`, infinity, or a 64-bit integer.
