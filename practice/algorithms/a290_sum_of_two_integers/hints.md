**Hint 1.** Add two small numbers in binary on paper, the way you learned column addition. In one
column, with no carry coming in, when is the sum bit 1, and when does a carry go to the next
column? Each answer is one bitwise operator.

**Hint 2.** `a ^ b` adds every column at once but forgets the carries. `a & b` marks the columns
that make a carry, and a carry lands one column to the left: `(a & b) << 1`. See
[bit manipulation](#/algo/learn/data-structures/bit-manipulation).

**Hint 3.** So `a + b` equals `(a ^ b) + ((a & b) << 1)`: another addition, but the carry has moved
left. Repeat with the new pair until the carry is 0. In 32 bits the carry falls off the top after at
most 32 rounds.

**Hint 4.** Python's integers have no fixed width: a negative number behaves as if it had
infinitely many 1s, so the carry never falls off and the loop never ends. Keep every value to 32
bits with `& 0xFFFFFFFF`. At the end, a result with bit 31 set stands for a negative number;
`~(x ^ 0xFFFFFFFF)` turns it into one without using `-`.
