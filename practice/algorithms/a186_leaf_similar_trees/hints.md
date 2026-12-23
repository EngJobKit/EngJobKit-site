**Hint 1.** Which traversal meets the leaves from left to right? Any depth-first order does, as long
as it goes into the left child before the right one.

**Hint 2.** The direct way: collect each tree's leaves into a list (a node is a leaf when both
children are missing) and compare the two lists. That is O(n1 + n2) time.

**Hint 3.** The usual follow-up: can you stop at the first difference, and avoid storing all the
leaves? Walk both trees at once, producing one leaf from each at a time.

**Hint 4.** Give each tree its own explicit stack (or, in Python, a generator that `yield`s leaves).
Pop until you reach a leaf, pushing the right child before the left so the left is walked first.
Compare one leaf from each; the trees match only if both run out at the same moment. Each stack
holds O(h) nodes.
