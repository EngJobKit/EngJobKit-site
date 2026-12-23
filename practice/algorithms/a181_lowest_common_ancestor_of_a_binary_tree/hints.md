**Hint 1.** Stand at the root. If you knew whether `p` and `q` are in the left subtree or the right
one, could you say where the answer is? What does that cost if you have to search a subtree to
find out, at every level on the way down?

**Hint 2.** Turn it around and work bottom-up instead: let each subtree report what it contains.
What should a call on a subtree return so that its parent can decide, with no further searching?

**Hint 3.** Have each call return the node it found: `None` if neither value is below it, the node
holding `p` or `q` if it reached one, or the answer if both turned up. A node that hears back
something from **both** children is where the paths to `p` and `q` split.

**Hint 4.** Return the node itself as soon as its value is `p` or `q`, without searching below it:
if the other value is down there, this node is the answer anyway. One post-order pass, O(n) time and
O(h) stack. Return the found node's `.val` at the end.
