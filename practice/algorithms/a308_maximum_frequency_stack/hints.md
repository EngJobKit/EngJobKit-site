**Hint 1.** The direct version keeps a list. Each pop counts every value, finds the highest
count, then scans down from the top for the first value with that count and removes it: O(n) per
pop. What does a pop really need to know, and could you keep that up to date as you go instead?

**Hint 2.** A [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from value to count,
updated by every push and pop, and the highest count so far, tell you which frequency to pop
from. They don't tell you which of the values with that frequency is nearest the top.

**Hint 3.** Group the copies by frequency. When a value gets its f-th copy, push it on a separate
stack for frequency f. Among the values with the highest frequency, the one nearest the top of the
real stack is the one that reached that frequency last: the top of that frequency's stack.

**Hint 4.** `pop()` takes the top of the stack for the highest frequency and lowers that value's
count. If that stack is now empty, the highest frequency drops by one, and the stack below can't
be empty: it holds the value you just popped. Never move a value between the stacks; its other
copies are already in the lower ones, in the right order.
