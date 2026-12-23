**Hint 1.** The leading zeros count. Reversing 1 gives 2^31, not 1, because 1 is 31 zeros followed
by a 1. Whatever you do has to treat `n` as exactly 32 bits.

**Hint 2.** Reversing the decimal digits of a number pops the last digit with `% 10` and pushes it
with `* 10 +`. Binary works the same way, with bit operations.

**Hint 3.** `n & 1` is the lowest bit and `n >> 1` removes it. `(result << 1) | bit` appends a bit
on the right of `result`.

**Hint 4.** Pop from `n` and push onto `result` exactly 32 times, starting with `result = 0`. The
bit popped first gets shifted left 31 more times, so it ends up at the top.
