**Hint 1.** You need one number per level: the sum of the values on it. Which traversal hands you
the nodes one level at a time?

**Hint 2.** Breadth-first search with a queue. At the start of each round the queue holds exactly
one whole level: read `len(queue)`, take out that many nodes while adding up their values, and
queue their children for the next round.

**Hint 3.** Keep the best sum seen so far and its level. Start the best sum at minus infinity, not
0: when every value is negative, every level sums to less than 0. Replace the best only when a
level's sum is strictly greater, so a tie keeps the earlier level.

**Hint 4.** Depth-first search works too if it carries the depth: add each value to `sums[depth]`,
then return the first index of the maximum, plus one (levels are numbered from 1). Either way it
is O(n). Avoid walking down from the root once per level, which is O(n · h).
