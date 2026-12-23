**Hint 1.** Scan from left to right, counting how many `(` are open. When a `)` arrives with nothing
open, can it ever be part of a valid result? What does that say about which `)` to remove?

**Hint 2.** Every `)` that arrives with nothing open must go, and removing just those is enough to
fix every `)`. What can still be wrong at the end of the scan?

**Hint 3.** Some `(` may still be open when the string ends: they were never closed, and they have
to go too. To know *which* ones, keep their indices on a
[stack](#/algo/learn/patterns/stacks-and-monotonic-stacks): push the index of each `(`, and pop
one for each `)` that closes it.

**Hint 4.** Mark the unmatched `)` during the scan and the indices left on the stack after it, then
build the answer in one pass that skips the marked positions. Deleting characters from a string or
list one at a time is O(n) per deletion, so build the result instead.
