**Hint 1.** ANDing every number works, but the range can hold two billion numbers. Write a few
ranges in binary, one number per row, and look at which columns survive the AND.

**Hint 2.** A bit of the answer is 1 only if that bit is 1 in every number of the range. As you
count up, the low bits change all the time and the high bits rarely. Which bits are the same in
`left` and `right`, and does every number between them share those bits?

**Hint 3.** The answer is the binary prefix that `left` and `right` share, followed by zeros. At
the first bit where they differ, `left` has a 0 and `right` a 1, and the range passes through a
number of the form "prefix, 0, then all 1s" and the next one, "prefix, 1, then all 0s", whose AND
clears every bit from there down.

**Hint 4.** Shift both numbers right one bit at a time until they're equal, counting the shifts.
What's left is the common prefix: shift it back left by the count. That's at most 31 steps.
