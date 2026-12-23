**Hint 1.** To average a level you need two numbers: the sum of its values and how many there are.
How can you visit the nodes so that each level's nodes come together?

**Hint 2.** A queue visits a tree level by level: take a node from the front, add its children at
the back. Read the queue's length at the start of each round: exactly that many nodes are the
current level, and the children they add belong to the next round.

**Hint 3.** Depth-first works too: carry each node's depth down the recursion and keep a running sum
and count per depth in two lists. Divide at the end.

**Hint 4.** In Java or C++, add in a `long` (or a `double`), not an `int`: two values near 2^31
already overflow. Divide as floating point, not integer division. Each node is visited once: O(n)
time.
