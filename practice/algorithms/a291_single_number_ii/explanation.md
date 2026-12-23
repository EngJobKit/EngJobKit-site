## Understand the problem

Every value comes in threes except one, and we return the odd one out. In Example 1,
`[6, 1, 6, 6]`, the answer is 1.

The famous trick for the version where everything else comes in **pairs** is XOR: `x ^ x == 0`,
so pairs cancel and the single number is what's left. With triples it breaks, because
`x ^ x ^ x == x`. On Example 1, XOR gives `6 ^ 1 ^ 6 ^ 6 == 6 ^ 1 == 7`, which isn't even in the
list. We need something that cancels in threes.

Cases to keep in mind:

- **One number**: `[42]` has no triples at all.
- **The single number is 0**, or 0 is one of the tripled values.
- **Negative numbers**, on either side: a negative single among positives, and a positive single
  among negatives. These test the sign bit.
- **Values near the limits**, ±(2^31 - 1).

## Brute force: count the values

Counting each value with `nums.count(x)` scans the whole list for every element: **O(n^2)**, about
10^8 steps at the largest size, which the time-limited test rejects.

A dict of counts is the natural fix:

```python
from collections import Counter


def single_number_with_counts(nums: list[int]) -> int:
    counts = Counter(nums)
    return next(x for x, c in counts.items() if c == 1)
```

**O(n)** time, but **O(n)** extra space: one entry per distinct value, about n / 3 of them.
Sorting and checking the values in steps of three also works, in O(n log n). Both are fine
answers to start with. The follow-up asks for O(n) time with
[O(1) extra space](#/algo/learn/complexity/space-complexity), and that needs the bits.

## The key insight: count each bit modulo 3

Stop looking at whole numbers and look at one bit position at a time. Count how many numbers have
that bit set. A value that appears three times has the bit either in all three copies or in none,
so it adds 3 or 0 to the count. The single number adds 1 or 0. So **the count modulo 3 is the
single number's bit**.

Here is `[6, 3, 6, 6, 4, 3, 3]`, where 6 and 3 come in threes and 4 is single:

```grid
collabels: "bit 2" "bit 1" "bit 0"
rowlabels: 6 3 6 6 4 3 3 count "mod 3"
1 1 0
0 1 1
1 1 0
1 1 0
1 0 0
0 1 1
0 1 1
4 6 3
1 0 0
highlight: 4,0 8,0
caption: the counts are 4, 6 and 3; modulo 3 they are 1 0 0, which is 4 in binary
```

The order of the numbers doesn't matter, and nothing is stored per value: one counter at a time,
32 times over. Reading and setting bit `i` uses the usual
[masks](#/algo/learn/data-structures/masks): `(x >> i) & 1` and `result |= 1 << i`.

## The sign bit in Python

The numbers are 32-bit signed integers, so bit 31 is the sign bit, and a negative number has it
set. Java and C++ need no special care: count bit 31 like the others, set it in the result, and the
result is negative.

Python's integers have no fixed width. A negative one behaves as if it had infinitely many 1s on
the left, and `>>` copies the sign in, so `(x >> 31) & 1` is 1 for every negative `x`: the counting
is right. The trouble is the last step. `result |= 1 << 31` adds 2^31, a large **positive**
number, so for a negative answer the loop builds the 32-bit pattern read as unsigned, which is the
true value plus 2^32. Subtract it back off:

| The answer | Bits counted | `result` after the loop | After `result -= 1 << 32` |
|---|---|---|---|
| 9 | `00000000 ... 00001001` | 9 | (bit 31 clear: unchanged) |
| -7 | `11111111 ... 11111001` | 4294967289 | -7 |

Without that line the solution returns 4294967289 for -7. Counting more bits doesn't help: every
negative number has bits 32, 33 and so on set too, so the loop would never have a last bit.

## The solution

```solution
```

**Why it works.** Bit by bit, the tripled values contribute a multiple of 3 to the count, so
`count % 3` is 1 exactly where the single number has a 1. Setting those bits rebuilds its 32-bit
pattern, and the last step reads bit 31 as the sign.

## Complexity

- **Time: O(n)**, or O(32n) to be precise: 32 passes over the list, about 10^6 steps for
  3 · 10^4 numbers. The time-limited test only rejects the quadratic `nums.count` scan, so a dict
  passes it too.
- **Space: O(1).** A counter and the result. The tests can't measure space, so it's up to you to
  show the interviewer the O(1) version.

## One pass: a counter per bit in two variables

The bit counts only matter modulo 3, so each bit position needs a counter that goes 0, 1, 2, 0...
That takes two bits per position. Store the low bit of every counter in one integer, `ones`, and
the high bit in another, `twos`. Then the bitwise operators update all 32 counters at once, in a
single pass with no per-bit loop:

```mermaid
stateDiagram-v2
  direction LR
  C0: count 0, twos 0 ones 0
  C1: count 1, twos 0 ones 1
  C2: count 2, twos 1 ones 0
  C0 --> C1: bit is 1
  C1 --> C2: bit is 1
  C2 --> C0: bit is 1
```

A 0 bit leaves its counter where it is. Two lines do the moves for every column:

```python
def single_number_one_pass(nums: list[int]) -> int:
    ones = twos = 0
    for x in nums:
        ones = (ones ^ x) & ~twos  # toggle the low bit, but not in columns at count 2
        twos = (twos ^ x) & ~ones  # toggle the high bit, but not in columns now at count 1
    return ones  # every column at count 1 is a bit of the single number
```

Check a column whose bit of `x` is 1. From count 0, `ones` becomes 1 and `twos` stays 0. From
count 1, `ones` becomes 0 and `twos` becomes 1. From count 2, `ones` stays 0 because `twos` blocks
it, and `twos` returns to 0. On `[6, 3, 6, 6, 4, 3, 3]`, in binary:

```grid
collabels: x ones twos
rowlabels: start "+6" "+3" "+6" "+6" "+4" "+3" "+3"
_ 000 000
110 110 000
011 101 010
110 001 100
110 011 000
100 111 000
011 100 011
011 100 000
highlight: 4,1 7,1
caption: after the third 6, ones is 011: only 3 has been seen once. At the end it is 100 = 4
```

This is O(n) with a smaller constant, and it needs no sign fix even in Python: the infinitely many
sign bits are just more columns, all updated the same way, so `ones` ends as -7 when the answer is
-7. It's harder to come up with in an interview, though. The bit-counting version is easy to
explain and to get right, and an interviewer will accept either.

## Pitfalls and variations

- **Reaching for XOR alone.** It cancels pairs, not triples.
- **Forgetting the sign in Python.** The answer for a negative single comes out 2^32 too large.
- **Looping over `x.bit_length()` bits.** It changes from number to number, and for negative
  numbers it doesn't count the sign. Use a fixed 32.
- **`count % 3 == 1` or `!= 0`.** Both work here, since every count is 3k or 3k + 1.
- **Precedence.** `x >> i & 1` happens to work (shifts bind tighter than `&`), but in Java and C++
  `x & 1 == 0` means `x & (1 == 0)`. Bracket bit tests.
- **Generalize: every value appears k times except one, which appears p times** (p not a multiple
  of k). Count each bit modulo k; the bit is set where the count isn't a multiple of k.
- **Single Number III: two singles among pairs.** XOR everything to get `d = a ^ b`. Any 1 bit of
  `d` is a column where `a` and `b` differ; `d & -d` picks the lowest. Split the numbers by that
  bit and XOR each half: each half holds one single and whole pairs.
- **When is the dict the better answer?** Almost always in production: it is clearer, and O(n)
  memory is rarely the problem. Say so, then show the bits because the follow-up asks.

The XOR tricks for pairs are in [Counting Bits](#/algo/problem/a55_counting_bits); adding with the
same column-by-column view is [Sum of Two Integers](#/algo/problem/a290_sum_of_two_integers).
