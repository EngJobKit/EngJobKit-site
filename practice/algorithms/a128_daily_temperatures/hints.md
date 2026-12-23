**Hint 1.** Scanning forward from every day is O(n²), and slowest when nobody finds a warmer day.
Turn it around: when a warm day arrives, which of the earlier days does it answer? Do those days
matter after that?

**Hint 2.** Keep the days that are still waiting for a warmer day. A new day answers every waiting
day that is colder than it. What can you say about the temperatures of the days left waiting,
from the oldest to the newest?

**Hint 3.** They never go up, so the coldest waiting day is the newest one. Keep them on a
[monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks): a new day pops waiting days
from the top while they are colder, and stops at the first one that isn't.

**Hint 4.** Store **indices** on the stack, not temperatures: when day `i` pops day `j`, the answer
for `j` is `i - j`. Pop only on strictly colder, so equal days keep waiting. Start the answers at
`0`, and the days never popped are already right.
