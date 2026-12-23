**Hint 1.** Add 237 and 85 on paper. Which digits do you add first? Where are those digits in the
lists?

**Hint 2.** The heads hold the ones digits, so walking both lists from the front adds column by
column, right to left, just as on paper. The only thing one column passes to the next is the
carry, which is 0 or 1.

**Hint 3.** The lists can have different lengths. When one runs out, treat its digit as 0 and
keep going until both are used up.

**Hint 4.** Don't stop when both lists end: if a carry is left over, it becomes one more digit
(999 + 1 = 1000). Looping `while l1 or l2 or carry` covers all of it, and a dummy node in front
of the result avoids a special case for the first digit.
