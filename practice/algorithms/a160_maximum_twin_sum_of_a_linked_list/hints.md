**Hint 1.** Copying the values into an array makes this easy: pair `a[i]` with `a[n - 1 - i]`.
That costs O(n) extra space. What stops you from doing the same on the list directly?

**Hint 2.** A singly linked list can't walk backwards from its end. But if the second half were
reversed, its nodes would come in exactly the order the twins of the first half need.

**Hint 3.** Find the start of the second half with slow and fast pointers, reverse it in place,
then walk the first half and the reversed second half together, one node from each per step. See
[reversing in place](#/algo/learn/patterns/reversing-in-place).

**Hint 4.** The length is even, so `while fast and fast.next` stops `slow` exactly on index
`n / 2`, the first node of the second half. Reverse the second half back afterwards if the caller
still needs the list.
