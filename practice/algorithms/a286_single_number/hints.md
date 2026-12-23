**Hint 1.** Counting how often each value appears answers it: a dict, or a set that you add a value
to the first time and remove it from the second time. That's O(n) time but O(n) space. The
follow-up asks for a constant amount of memory.

**Hint 2.** You need an operation that makes the two copies of a value cancel out, whatever their
positions and whatever sits between them. Think about the
[bitwise operators](#/algo/learn/data-structures/bit-manipulation).

**Hint 3.** XOR: `x ^ x == 0`, `x ^ 0 == x`, and the order of the operands doesn't matter.

**Hint 4.** Start with 0 and XOR in every number. Each pair cancels, so what remains is the single
number.
