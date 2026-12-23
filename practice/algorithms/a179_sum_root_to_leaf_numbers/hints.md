**Hint 1.** You could collect each root-to-leaf path as a string of digits and convert it at the
leaf. That works, but think about what happens to a number when you write one more digit after
it: what does 20 become when you append 3?

**Hint 2.** Appending digit `d` to number `x` gives `x * 10 + d`. So carry the number built so far
down the tree as an argument: each child receives its parent's number, extends it with its own
digit, and passes it on.

**Hint 3.** Add a number to the answer only at a leaf (both children `None`). A node with one child
is not a leaf, and a missing child should contribute 0, not the number so far, or every node with
one child gets counted twice.

**Hint 4.** The recursive function can return the sum of the leaf numbers below it: a leaf returns
its number, any other node returns the sum of its children's results. That is O(n) time and O(h)
space for a tree of height h.
