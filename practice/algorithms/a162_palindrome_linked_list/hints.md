**Hint 1.** Copying the values into an array and comparing it with its reverse takes O(n) space.
The follow-up asks for O(1): you may only rearrange the list itself.

**Hint 2.** A palindrome's second half, read backwards, equals its first half. A singly linked
list can't be read backwards, but its second half can be reversed in place.

**Hint 3.** Find the end of the first half with slow and fast pointers, reverse everything after
it, then walk the first half and the reversed second half together, comparing values. With an odd
length, put the middle node in the first half; the comparison then ignores it.

**Hint 4.** Stop comparing when the reversed half runs out (it is never the longer one). Reverse
it back before returning, so the caller's list is unchanged. See
[reversing in place](#/algo/learn/patterns/reversing-in-place).
