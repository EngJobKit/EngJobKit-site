**Hint 1.** A set finds it in one pass, and sorting puts the copies side by side. One uses O(n)
memory and the other changes the array (or copies it). Notice that every value is also a valid
index into `nums`.

**Hint 2.** Treat each index `i` as a node with an arrow to index `nums[i]`. No value is 0, so
nothing points at index 0. Start there and follow the arrows: where must the walk end up, and
what does the place where it closes a loop say about `nums`?

**Hint 3.** The walk runs into a cycle, and the node where it enters the cycle has two arrows
pointing at it, from two different indices. So the entrance *is* the duplicate value. Finding a
cycle's entrance in O(1) space is a linked list problem you may know.

**Hint 4.** Floyd's algorithm: move `slow = nums[slow]` and `fast = nums[nums[fast]]` from 0
until they meet. Then put one pointer back at 0 and move both one step at a time; they meet at
the entrance. (Another O(1)-space route: binary search on the value, counting how many entries
are `<= mid`.)
