**Hint 1.** Play out a few small cases by hand. Removing someone from your own party never helps,
so the only question is which opponent to remove. Which opponent is the most dangerous?

**Hint 2.** The opponent who will act **next**, counting forward from you and wrapping around to the
start of the next round. Any other opponent acts later, so anything they could do, the next one can
do sooner. Removing the next opponent is never worse (a [greedy](#/algo/learn/patterns/greedy)
choice you can justify with an exchange argument).

**Hint 3.** Simulating that with a list, scanning for the next opponent and deleting them, is
O(n²) for 10^5 senators. Instead keep two queues: the indices of the Radiant senators and of the
Dire senators, in turn order. Compare the two fronts: the smaller index acts first and removes the
other.

**Hint 4.** The senator who acted keeps their vote for the next round, so they go to the back of
their queue, with index `i + n` so that they come after everyone still to act in this round. When
one queue is empty, the other party wins.
