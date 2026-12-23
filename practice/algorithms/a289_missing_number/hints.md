**Hint 1.** A set of the numbers answers "is `i` here?" in O(1), so checking 0 to `n` against it is
O(n) time. It costs O(n) space, though. Sorting would also work, in O(n log n). The follow-up asks
for neither.

**Hint 2.** You know exactly which numbers should be there: all of 0 to `n`. Is there a single
value you can compute for the whole range, and again for the list, whose difference is the missing
number?

**Hint 3.** The sum. `0 + 1 + ... + n` is `n * (n + 1) / 2`, and the list's sum is short by exactly
the missing number.

**Hint 4.** XOR works too, and can't overflow: XOR together every number from 0 to `n` and every
number in the list. Each number that is present appears twice and cancels, leaving the missing one.
