**Hint 1.** You can't store infinitely many numbers, but you don't need to. After any number of
calls, which numbers are missing from the set? How could you describe all the numbers above them
at once?

**Hint 2.** If no number had ever been added back, the set would be "everything from `next`
upward", and one integer `next` would describe it. `popSmallest` would return `next` and add 1 to
it.

**Hint 3.** A number added back is always below `next` (a number at or above `next` is still in
the set). Keep those numbers apart from the endless part, in a structure that gives you the
smallest quickly: a min-heap. Any of them is smaller than `next`, so check the heap first.

**Hint 4.** The same number can be added back twice. Keep a [hash set](#/algo/learn/data-structures/hash-maps-and-sets)
of the numbers in the heap and skip duplicates, and remove a number from it when it is popped.
Both methods are then O(log n).
