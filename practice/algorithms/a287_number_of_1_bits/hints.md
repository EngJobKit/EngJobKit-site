**Hint 1.** `n & 1` is the last bit of `n`, and `n >> 1` drops it. Repeat until `n` is 0, adding up
the last bits.

**Hint 2.** That takes a step for every bit, 0s included. To take a step per 1 instead, you need a
way to remove one 1 bit at a time.

**Hint 3.** Write out `n` and `n - 1` in binary, one above the other, for a few numbers such as 22
(10110) and 24 (11000). Which bits change?

**Hint 4.** Subtracting 1 flips the lowest 1 and the 0s below it, so `n & (n - 1)` is `n` with its
lowest 1 cleared. Count how many times you can do that before `n` reaches 0. The
[bit manipulation](#/algo/learn/data-structures/bit-manipulation) page has this trick and others.
