**Hint 1.** Work a few numbers by hand. Besides reaching 1, what else can the sequence do? Could
it grow forever?

**Hint 2.** It can't grow forever. A number with d digits becomes at most 81 · d, which is far
smaller once d is 4 or more, so after a step or two every number is below 1,000. Only finitely many
numbers are left, so the sequence must eventually reach 1 or repeat a number.

**Hint 3.** Keep a set of the numbers you have seen. Stop when you reach 1 (happy) or meet a number
from the set (a loop without 1).

**Hint 4.** To use no extra memory, treat each number as a node whose next node is its digit-square
sum: the sequence is a linked list that ends in a cycle. Move a slow pointer one step and a fast
pointer two steps at a time until the fast one reaches 1 or they meet
([fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers)).
