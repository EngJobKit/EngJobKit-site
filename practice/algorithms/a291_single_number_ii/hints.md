**Hint 1.** A dict of counts solves it in O(n) time but O(n) space. For the follow-up, recall the
version where every other value appears twice: XOR cancels pairs. Why does it fail here? Try
`6 ^ 6 ^ 6`.

**Hint 2.** Look at one bit position at a time. Count how many of the numbers have that bit set.
What can a value that appears three times add to the count?

**Hint 3.** Each tripled value adds 0 or 3 to a bit's count, so the count modulo 3 is that bit of
the single number. Do this for all 32 bits and assemble the answer with
[masks](#/algo/learn/data-structures/masks): `(x >> bit) & 1` reads a bit, `result |= 1 << bit`
sets one.

**Hint 4.** Negative numbers: bit 31 is the sign bit. Java and C++ get it right for free. In
Python, `(x >> 31) & 1` reads it correctly, but `1 << 31` is a positive number, so if bit 31 of the
result is set, subtract `2^32` to get the negative value back.
