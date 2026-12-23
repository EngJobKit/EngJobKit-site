## Understand the problem

Write `n` in binary and count the 1s. The input is an *unsigned* 32-bit number, 0 to
4,294,967,295, so all 32 bits are value bits and there is no sign. Cases worth saying out loud:

- **0** has no 1s, and **2^32 - 1** has all 32.
- **Powers of two** have exactly one 1.
- **Values from 2^31 up** use the top bit. In a language whose 32-bit `int` is signed, that bit
  pattern reads as a negative number, which is why Java and C++ get `n` here as a 64-bit integer.

## Brute force: check every bit

`n & 1` is the last bit and `n >> 1` shifts it away (see
[bit manipulation](#/algo/learn/data-structures/bit-manipulation)):

```python
def hamming_weight(n: int) -> int:
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count
```

The loop runs once per bit up to the highest 1, at most 32 times. Python can also do it in one
call, `bin(n).count("1")` or `n.bit_count()` (Python 3.10+), as can Java (`Long.bitCount`) and C++
(`__builtin_popcountll`, or `std::popcount` on an unsigned type).

With at most 32 bits, everything here is O(1), and no test can tell these approaches apart, so the
tests check correctness only. What separates them is how the work grows with the number of bits,
b: this loop is O(b) (see [what Big O measures](#/algo/learn/complexity/what-big-o-measures)). The
interviewer wants to hear about the next one.

## The key insight: n & (n - 1) clears the lowest 1

Subtracting 1 turns the lowest 1 bit into a 0 and every 0 below it into a 1, and leaves the higher
bits alone. ANDing with the original keeps the higher bits and clears everything from the lowest 1
down. So each `n &= n - 1` removes exactly one 1, and the number of steps until `n` is 0 is the
answer. For 22 = 10110:

```grid
collabels: 4 3 2 1 0
rowlabels: n "n - 1" "n & (n-1)"
1 0 1 1 0
1 0 1 0 1
1 0 1 0 0
highlight: 0,3 2,3
caption: step 1: the lowest 1 (bit 1) is cleared, 22 becomes 20
---
collabels: 4 3 2 1 0
rowlabels: n "n - 1" "n & (n-1)"
1 0 1 0 0
1 0 0 1 1
1 0 0 0 0
highlight: 0,2 2,2
caption: step 2: bit 2 is cleared, 20 becomes 16
---
collabels: 4 3 2 1 0
rowlabels: n "n - 1" "n & (n-1)"
1 0 0 0 0
0 1 1 1 1
0 0 0 0 0
highlight: 0,0 2,0
caption: step 3: bit 4 is cleared, 16 becomes 0. Three steps, three 1s
```

The bit-by-bit loop takes five steps for 22, one per bit; this one takes three, one per 1. For
2^31 it's 32 steps against 1. Finding work that only touches what matters is the usual
[optimize](#/algo/learn/approach/optimize) move, even at this small scale.

## The solution

```solution
```

**Why it works.** Let the lowest 1 of `n` be bit k. Below it, `n` has only 0s. `n - 1` borrows from
bit k: bit k becomes 0, bits below it become 1s, and bits above k are unchanged. In `n & (n - 1)`
the bits above k survive (they're equal in both), bit k is 0 in `n - 1`, and the bits below k are 0
in `n`. So exactly one 1, the lowest, is gone.

## Complexity

- **Time: O(k)**, where k is the number of 1 bits: at most 32 steps.
- **Space: O(1).**

## Pitfalls and variations

- **Negative numbers in Python.** A negative int behaves as if it had infinitely many 1 bits on the
  left, so both loops above never end for it. If a value might be negative, mask it to 32 bits
  first: `n & 0xFFFFFFFF`.
- **A signed 32-bit `int` holding an unsigned value** (as in some versions of this problem in
  Java). Values from 2^31 up are negative there. `n & (n - 1)` still works, since subtraction wraps
  around, but the shifting loop must use `>>>`, which shifts in 0s. `>>` copies the sign bit, so
  `n` gets stuck at -1.
- **Precedence in Java and C++.** `n & 1 == 0` means `n & (1 == 0)`: a compile error in Java and
  always false in C++. Write `(n & 1) == 0`.
- **Is `n` a power of two?** Exactly when `n > 0` and `n & (n - 1) == 0`: it has a single 1.

**Follow-up: many calls.** A table of the counts for all 256 bytes turns each call into four
lookups:

```python
BYTE_COUNTS = [bin(b).count("1") for b in range(256)]


def hamming_weight(n: int) -> int:
    return (
        BYTE_COUNTS[n & 0xFF]
        + BYTE_COUNTS[(n >> 8) & 0xFF]
        + BYTE_COUNTS[(n >> 16) & 0xFF]
        + BYTE_COUNTS[n >> 24]
    )
```

More variations:

- **Many calls, without a table.** Count in parallel: add neighbouring bits into 16 two-bit
  counts, then those into 8 four-bit counts, then into bytes, and sum the bytes. It takes four
  lines of masks and shifts (the masks are 0x55555555, 0x33333333 and 0x0F0F0F0F). Processors
  also have a single instruction for it (`POPCNT`), which the built-ins use.
- **Hamming distance.** The number of bits where `a` and `b` differ is the count of 1s in `a ^ b`.
- **Counting the 1s of every number from 0 to n** reuses earlier answers instead:
  [Counting Bits](#/algo/problem/a55_counting_bits).
