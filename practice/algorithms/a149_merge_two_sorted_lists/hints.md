**Hint 1.** The first node of the result is the smaller of the two heads. Once it's taken, which
two nodes compete for the second place?

**Hint 2.** Keep one pointer in each list, at its smallest node not yet merged. Take the smaller
of the two, append it to the result and advance that pointer. Repeat.

**Hint 3.** Appending the very first node is a special case (there is no tail yet) unless you
start the result with a dummy node and keep a `tail` pointer. Return `dummy.next` at the end.

**Hint 4.** When one list runs out, the rest of the other is already sorted and no smaller than
anything merged so far. Attach it in one step: `tail.next = list1 or list2`.
