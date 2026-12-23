**Hint 1.** Forget the zigzag for a moment. How would you collect each level's values left to
right? A queue, read one level per round, does it in O(n).

**Hint 2.** Once you have one level's values in left-to-right order, what small change gives you the
zigzag? Which levels need it?

**Hint 3.** Tempting but wrong: flipping the order in which you queue each node's children on
alternate levels. Try it on a level whose nodes come from two different parents and compare with
the expected answer.

**Hint 4.** Reverse the list of every odd-numbered level (counting the root's level as 0) before
appending it, or fill each level from the back with a deque's `appendleft`. Each value is moved
O(1) times, so the whole thing stays O(n). An empty tree returns `[]`.
