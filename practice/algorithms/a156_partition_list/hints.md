**Hint 1.** With an array you would copy the small values into one list and the rest into
another, then concatenate. Can you do the same with the nodes themselves, without copying?

**Hint 2.** Walk the list once and detach each node onto the end of one of two new lists: one for
values below `x`, one for the rest. Appending in the order you visit keeps each group stable.

**Hint 3.** Start each of the two lists with a dummy node and keep a pointer to its tail, so
appending is O(1) and an empty group needs no special case. See
[dummy heads](#/algo/learn/patterns/dummy-heads-and-merging).

**Hint 4.** At the end, link the first list's tail to the second list's first real node, and set
the second list's tail's `next` to `None`. Without that last step its old `next` can point back
into the list and make a cycle.
