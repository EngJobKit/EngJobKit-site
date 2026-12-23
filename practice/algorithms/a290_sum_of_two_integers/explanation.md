## Understand the problem

With `+` and `-` gone, addition has to be rebuilt from the bitwise operators. First,
[clarify](#/algo/learn/approach/clarify-and-work-examples) the width: the statement says 32-bit
signed integers, as in Java or C++. That matters for negative numbers, which are stored in two's
complement: -12 is the 32-bit pattern of 2^32 - 12, `11111111 11111111 11111111 11110100`. Add two
such patterns as if they were unsigned, keep the low 32 bits, and the result is the right signed
sum. So one adder handles positive and negative numbers alike, as long as it works in exactly 32
bits.

Column addition in binary makes two things in each column: a sum bit and a carry into the next
column. With no carry coming in:

| bit of `a` | bit of `b` | sum bit | carry out |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

The sum column is exactly XOR (1 when the bits differ) and the carry column is exactly AND (1 when
both are 1). See [bit manipulation](#/algo/learn/data-structures/bit-manipulation) for the operators.

Cases to try: 0 on either side, two negatives (-6 + -9 = -15), a number plus its negation
(Example 3), sums near ±2·10^9, and -1 + 1, where a carry runs through all 32 bits and off the top.

## Brute force: one column at a time

Counting up from `a` one step at a time is legal (an increment can be done with bit operations) but
takes up to a billion steps. The sensible baseline does what you do on paper: walk the 32 columns
from right to left with a carry bit, which is how a ripple-carry adder in hardware works.

```python
def add_column_by_column(a: int, b: int) -> int:
    result, carry = 0, 0
    for i in range(32):
        x, y = (a >> i) & 1, (b >> i) & 1
        result |= (x ^ y ^ carry) << i  # the sum bit of this column
        carry = (x & y) | (carry & (x ^ y))  # two or three 1s in the column make a carry
    return result if result <= 0x7FFFFFFF else ~(result ^ 0xFFFFFFFF)
```

It reads bit `i` of a negative Python number correctly (`>>` copies the sign bit in from the left),
and the last line, explained below, turns the 32 bits back into a signed number. It always takes
32 steps: **O(1)** for a fixed width, O(w) for w-bit numbers. That is already fast. Its weak spot
is that it needs a loop counter, and in Java or C++ `i++` is the operator we were told not to use.

## The key insight: add every column at once, then add the carries

XOR gives every column's sum bit at once, and `(a & b) << 1` gives every column's carry, already
moved to the column it goes into. Together they account for every 1:

> `a + b == (a ^ b) + ((a & b) << 1)`

The right side is still an addition, but of a new pair. So loop: replace `a` with the sum without
carries and `b` with the carries, and stop when there are no carries left. Then `a ^ 0 == a` is the
answer. Example 1, 11 + 7, takes four rounds:

```grid
collabels: 4 3 2 1 0
rowlabels: a b "a ^ b" carry
0 1 0 1 1
0 0 1 1 1
0 1 1 0 0
0 0 1 1 0
highlight: 3,2 3,3
caption: round 1: 11 + 7 = 12 + 6. Bits 0 and 1 are both 1, so they carry
---
collabels: 4 3 2 1 0
rowlabels: a b "a ^ b" carry
0 1 1 0 0
0 0 1 1 0
0 1 0 1 0
0 1 0 0 0
highlight: 3,1
caption: round 2: 12 + 6 = 10 + 8
---
collabels: 4 3 2 1 0
rowlabels: a b "a ^ b" carry
0 1 0 1 0
0 1 0 0 0
0 0 0 1 0
1 0 0 0 0
highlight: 3,0
caption: round 3: 10 + 8 = 2 + 16
---
collabels: 4 3 2 1 0
rowlabels: a b "a ^ b" carry
0 0 0 1 0
1 0 0 0 0
1 0 0 1 0
0 0 0 0 0
highlight: 2,0 2,3
caption: round 4: no column has two 1s, so the carry is 0 and a ^ b = 18 is the sum
```

The loop always ends. `a & b` has no 1 below the lowest 1 of `b`, and the shift moves everything up
one more place, so the carry's lowest 1 climbs at least one column per round. In 32 bits it falls
off the top within 32 rounds, and usually far sooner.

## Python's integers have no top

In Java and C++ that loop is the whole solution: the carry out of bit 31 disappears because there
is no bit 32. Python's integers never overflow, and a negative one behaves as if it had infinitely
many 1s on the left. Watch -1 + 1 (the bits show only the low 8):

| Round | `a` | `b`, the carry |
|---|---|---|
| start | -1 = `...11111111` | 1 = `00000001` |
| 1 | -2 = `...11111110` | 2 = `00000010` |
| 2 | -4 = `...11111100` | 4 = `00000100` |
| k | -2^k: 1s from bit k up | 2^k |
| 32 | -2^32 | 2^32: in Java, this carry has fallen off and the loop is over |
| 33, 34, ... | -2^33, -2^34, ... | the carry keeps climbing, forever |

The carry meets another 1 in every column, so it never stops. The fix is a
[mask](#/algo/learn/data-structures/masks): `MASK = 0xFFFFFFFF` is 32 ones, and `x & MASK` keeps
the low 32 bits. Mask both inputs, so -1 becomes `0xFFFFFFFF`, and mask every new carry. The carry
in round 32 is then `2^32 & MASK == 0`, and the loop stops just as it would in Java.

That leaves `a` holding the sum's 32 bits as a non-negative Python number. If bit 31 (the sign bit)
is clear, the value is right already. If it is set, the 32-bit number was negative, and Python
needs it rewritten with 1s all the way up. For -12 + 4:

| Step | Value | Bits |
|---|---|---|
| the loop's result | 4294967288 | `11111111 11111111 11111111 11111000` |
| `a ^ MASK` flips the low 32 bits | 7 | `00000000 00000000 00000000 00000111` |
| `~` flips every bit | -8 | `...11111111 11111111 11111111 11111000` |

The low 32 bits come back unchanged and every bit above becomes 1, which is the negative number in
Python's terms. `a - 2**32` gives the same -8, but it uses `-`.

## The solution

```solution
```

**Why it's correct.** Each round keeps `a + b` the same, taken modulo 2^32 (the masks drop only
multiples of 2^32), and in two's complement modulo 2^32 is exactly 32-bit arithmetic. When `b`
reaches 0, `a` alone is the sum. The final line reads those 32 bits as a signed number.

Mask the carry inside the loop, not only the inputs and the result: `(a & b) << 1` can set bit 32,
and an unmasked carry on negative inputs keeps the loop going forever.

## Complexity

- **Time: O(1).** At most 32 rounds, one per bit, each a few bitwise operations. For w-bit
  integers it is O(w).
- **Space: O(1).**

Nothing slower is plausible, so the tests have no time limit. And no test can see the operators:
in any language, `return a + b` passes them. What an interviewer reads is the carry loop, why it
ends, and the 32-bit handling.

## Pitfalls and variations

- **No mask in Python.** -1 + 1 and 25 + -25 loop forever, and the run is stopped. Positive inputs
  still work, which hides the bug until a negative number shows up.
- **Masking only at the end.** By then the loop has already failed to end.
- **Converting back with `- 2**32`.** That's the forbidden operator. Use `~(a ^ MASK)`.
- **C++ signed overflow.** Overflowing a signed `int` is undefined behaviour, and shifting a
  negative `int` left was too before C++20. The C++ solution works on `uint32_t` copies, which wrap
  by definition. Java's `int` always wraps, so the Java loop is the plain one.
- **Precedence.** `a & b << 1` means `a & (b << 1)`: shifts bind tighter than `&`.
  [Test](#/algo/learn/approach/test-it) a case with carries, not just `0 + x`.
- **Follow-up: subtract without `-`.** In two's complement, `-b == ~b + 1`, so `a - b` is
  `getSum(a, getSum(~b, 1))`.
- **Follow-up: multiply without `*`.** Shift and add: for each 1 bit `i` of `b`, add `a << i` with
  `getSum`. That's how long multiplication works in binary.
- **Follow-up: 64-bit integers.** Use a 64-bit mask, `0xFFFFFFFFFFFFFFFF`, and bit 63 as the sign.
- **Follow-up: why don't CPUs loop like this?** The loop waits for carries to ripple, up to 32
  rounds. Hardware adders use carry-lookahead, which works out every column's carry in parallel
  from the same AND (generate) and XOR (propagate) signals.

Two more bit problems from the same toolbox: [Single Number II](#/algo/problem/a291_single_number_ii)
counts bits column by column, and [Counting Bits](#/algo/problem/a55_counting_bits) builds counts
from shifts.
