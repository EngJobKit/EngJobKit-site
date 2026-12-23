**Hint 1.** Counting every value in a hash map and returning the one with more than `n / 2`
copies is O(n) time and O(n) space, and a fine first answer. Sorting works too: where does the
majority element always end up in the sorted array?

**Hint 2.** For O(1) space, think of removing two elements with **different** values at a time.
Does the majority element stay the majority of what's left?

**Hint 3.** It does: each removal takes at most one copy of the majority, which has more copies
than everything else combined, so it can never run out first. Simulate those removals in one pass
by keeping a candidate and a count of its unmatched copies.

**Hint 4.** For each `x`: if the count is 0, make `x` the candidate. Then add 1 if `x` equals the
candidate, otherwise subtract 1. The candidate at the end is the answer (Boyer-Moore voting).
