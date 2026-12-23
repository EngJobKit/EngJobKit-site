**Hint 1.** Keeping every request and counting the recent ones on each `ping` is correct, but the
history grows without end. Which requests can never count again?

**Hint 2.** Times only increase, so the window only moves forward. A request older than
`t - 3000` is outside this window and every later one: it can be forgotten for good.

**Hint 3.** The requests you keep arrive in time order, and the ones you drop are always the
oldest. Add at one end and remove from the other: that is a
[queue](#/algo/learn/data-structures/stacks-and-queues).

**Hint 4.** In `ping(t)`, append `t`, then pop from the front while the front is less than
`t - 3000`, and return the queue's length. Each request is added once and removed at most once,
so each call is O(1) amortized. In Python use `collections.deque`, because `list.pop(0)` is O(n).
