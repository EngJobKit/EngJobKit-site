## Understand the problem

Bit i of `n` becomes bit 31 - i of the answer. The width is fixed at 32 bits, which is the whole
difficulty: 6 is `110`, but reversing those three digits gives `011`, which is 3. The answer is
1,610,612,736 because the 29 leading zeros of `n` become 29 trailing zeros. Cases worth trying
while you [clarify](#/algo/learn/approach/clarify-and-work-examples):

- **0** stays 0, and **2^32 - 1** (all ones) stays itself.
- **1** becomes 2^31, and **2^31** becomes 1.
- **Bit palindromes**, such as `0x80000001`, are unchanged.
- The answer is often 2^31 or more, too big for a signed 32-bit `int`.

## Brute force: go through a string

Format `n` as 32 binary digits, reverse the string, and parse it:

```python
def reverse_bits(n: int) -> int:
    return int(f"{n:032b}"[::-1], 2)  # 032b: binary, padded with zeros to 32 digits
```

This is O(32) and correct, so the tests accept it: every approach to this problem takes a few dozen
steps, and the tests check correctness only. Two notes. Without the padding, `bin(n)[2:][::-1]`
reverses only up to the highest 1, which is exactly the trap above. And it's a detour through text
for what the processor can do with a few register operations, so the interviewer will ask for the
bitwise version.

## The key insight: pop from one end, push onto the other

This is [Reverse Integer](#/algo/problem/a285_reverse_integer) in base 2, with bits for digits:

- **Pop** the lowest bit of `n`: `bit = n & 1`, then `n >>= 1`.
- **Push** it onto the right end of `result`: `result = (result << 1) | bit`.

The first bit popped is pushed first, so every later push shifts it one place further left. After
32 pushes it sits at bit 31, and the last bit popped, bit 31 of `n`, sits at bit 0. Here is the
same idea on 8 bits, reversing `00000110`:

```grid
rowlabels: n result
collabels: 7 6 5 4 3 2 1 0
0 0 0 0 0 1 1 0
0 0 0 0 0 0 0 0
highlight: 0,7
caption: start: result is empty (all zeros)
---
rowlabels: n result
collabels: 7 6 5 4 3 2 1 0
0 0 0 0 0 0 1 1
0 0 0 0 0 0 0 0
highlight: 1,7
caption: step 1: pop 0 from n, push it onto result
---
rowlabels: n result
collabels: 7 6 5 4 3 2 1 0
0 0 0 0 0 0 0 1
0 0 0 0 0 0 0 1
highlight: 1,7
caption: step 2: pop 1, push it: result shifts left and takes the new bit
---
rowlabels: n result
collabels: 7 6 5 4 3 2 1 0
0 0 0 0 0 0 0 0
0 0 0 0 0 0 1 1
highlight: 1,6 1,7
caption: step 3: pop 1, push it. n is now 0, but we are not done
---
rowlabels: n result
collabels: 7 6 5 4 3 2 1 0
0 0 0 0 0 0 0 0
0 1 1 0 0 0 0 0
highlight: 1,1 1,2
caption: after all 8 steps: the 5 zeros pushed since moved 011 to the top
```

Steps 4 to 8 push zeros, and each push moves the earlier bits one place up. Stopping when `n`
reaches 0 would skip them and return `00000011`, which is 3. With 32 bits the loop always runs 32
times. The [bit manipulation](#/algo/learn/data-structures/bit-manipulation) page has the
operators.

## The solution

```solution
```

**Why it works.** By induction: after k steps, `result` holds bits 0 to k - 1 of the original `n`
in reverse order (bit 0 highest), and `n` holds its remaining bits. Each step appends the next bit
below the ones already there. After 32 steps every bit is in place, and `result` has exactly 32
bits, so it never needs masking.

**In other languages.** Here Java and C++ use a 64-bit integer, so the 32-bit value is never
negative and `>>` is safe. On a real 32-bit `int` holding an unsigned value (as in some versions
of this problem), `n` is negative whenever bit 31 is set. In Java, use `>>>`, which shifts in zeros;
`>>` copies the sign bit. That doesn't change the answer here, because only 32 bits are ever popped,
but it matters as soon as a loop runs "while `n != 0`". In C++, use `uint32_t`.

## Complexity

- **Time: O(1)**: exactly 32 steps, or O(b) for a b-bit number.
- **Space: O(1).**

## Pitfalls and variations

- **Looping until `n` is 0.** Loses the leading zeros: 1 reverses to 1 instead of 2^31.
  [Test](#/algo/learn/approach/test-it) 1 and 2^31; they catch it immediately.
- **Shifting the wrong way.** Shifting `result` right or `n` left builds the original number again.
- **`result << 1` overflowing.** In Java and C++ with a 32-bit signed `int`, shifting a 1 into bit
  31 makes the value negative. The bits are still right, so print it as unsigned
  (`Integer.toUnsignedString`) or use an unsigned type.
- **Python's `~`.** `~x` is negative in Python (`~5 == -6`), so a bit trick that uses `~` must mask
  its result to 32 bits with `& 0xFFFFFFFF`.

**Follow-up: many calls.** Two common speed-ups:

- **A byte table.** Precompute the reversal of all 256 bytes. Split `n` into four bytes, look each
  one up, and reassemble them in the opposite order: four lookups instead of 32 steps.
- **Swap halves, then smaller blocks.** Reversing 32 bits is the same as swapping the two 16-bit
  halves, then the bytes inside each half, then the 4-bit groups, the pairs, and finally single
  bits. Each swap is one line of masks and shifts, so the whole thing takes five lines and no loop:

```python
def reverse_bits(n: int) -> int:
    n = (n >> 16) | ((n << 16) & 0xFFFFFFFF)  # swap the 16-bit halves
    n = ((n & 0xFF00FF00) >> 8) | ((n & 0x00FF00FF) << 8)  # swap bytes in each half
    n = ((n & 0xF0F0F0F0) >> 4) | ((n & 0x0F0F0F0F) << 4)  # swap 4-bit groups
    n = ((n & 0xCCCCCCCC) >> 2) | ((n & 0x33333333) << 2)  # swap pairs
    n = ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)  # swap neighbouring bits
    return n
```

Each mask picks the high or the low half of every block: `0xAA...` is `1010...`, the higher bit of
each pair. The same divide-and-conquer shape counts bits in parallel in
[Number of 1 Bits](#/algo/problem/a287_number_of_1_bits).
