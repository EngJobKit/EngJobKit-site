## Understand the problem

We need the number of 1 bits in every number from 0 to `n`. Written out up to 7, one column per
number:

```grid
collabels: 0 1 2 3 4 5 6 7
rowlabels: "bit 2" "bit 1" "bit 0" count
0 0 0 0 1 1 1 1
0 0 1 1 0 0 1 1
0 1 0 1 0 1 0 1
0 1 1 2 1 2 2 3
highlight: 3,0 3,1 3,2 3,3 3,4 3,5 3,6 3,7
caption: the bottom row is the answer for n = 7
```

Two small things to get right: the list has `n + 1` entries, because 0 is included, and `n = 0`
gives `[0]`.

## Brute force: count each number on its own

`x & 1` reads the last bit and `x >> 1` drops it (see
[bit manipulation](#/algo/learn/data-structures/bit-manipulation)), so this counts one number:

```python
def count_ones(x: int) -> int:
    ones = 0
    while x:
        ones += x & 1
        x >>= 1
    return ones
```

A number up to `n` has about log₂ n bits, so doing this for all of them is **O(n log n)**: at most 17
steps each for `n` = 100,000. That's fast enough here, and `bin(i).count("1")` or `i.bit_count()`
(Python 3.10+) does the same in one call. No time limit would tell it from the O(n) solution, so the
tests accept it. The interviewer is after the next step: each count can be read off an
earlier one.

## The key insight: a number is a smaller number plus one bit

Drop the last bit of 13 and you have 6, whose count is already in the list:

```grid
collabels: 3 2 1 0
rowlabels: "13" "6 = 13 >> 1"
1 1 0 1
_ 1 1 0
highlight: 0,3
caption: 13 is 6 (110) with a 1 written after it: count(13) = count(6) + 1 = 3
```

In general, `i` in binary is `i >> 1` followed by one more digit, `i & 1`. So

> `counts[i] = counts[i >> 1] + (i & 1)`

`i >> 1` is smaller than `i` for every `i` from 1 up, so if we fill the list from left to right the
value we need is always there. An answer built from answers to smaller versions of the same problem is
[dynamic programming](#/algo/learn/dynamic-programming/when-to-use-dp): `counts` is the table, and
`counts[0] = 0` is the base case.

```array
label: counts
values: 0 1 1 2 1 2 2 _
pointers: i>>1=3 i=7
highlight: 3
caption: i = 7 is odd: counts[3] + 1 = 3
---
label: counts
values: 0 1 1 2 1 2 2 3 _
pointers: i>>1=4 i=8
highlight: 4
caption: i = 8 is even: counts[4] + 0 = 1
---
label: counts
values: 0 1 1 2 1 2 2 3 1 _
pointers: i>>1=4 i=9
highlight: 4
caption: i = 9 is odd: counts[4] + 1 = 2
```

## The solution

```solution
```

The brackets around `i & 1` are needed. `+` binds tighter than `&`, so without them the line means
`(counts[i >> 1] + i) & 1`.

## Complexity

- **Time: O(n)**: one lookup, one shift, one AND and one addition per number.
- **Space: O(1)** besides the list we return.

## Two other ways to look back

Any rule that removes one known bit and lands on a smaller number works just as well.

**Clear the lowest 1.** `i & (i - 1)` is `i` without its lowest set bit, so it has exactly one 1
fewer:

```python
counts[i] = counts[i & (i - 1)] + 1
```

```grid
collabels: 3 2 1 0
rowlabels: "i = 12" "i - 1 = 11" "i & (i - 1)"
1 1 0 0
1 0 1 1
1 0 0 0
highlight: 0,1 2,1
caption: 12 & 11 = 8: the lowest 1 is gone, so count(12) = count(8) + 1 = 2
```

The same trick speeds up counting a single number: `while x: x &= x - 1` loops once per **1** rather
than once per bit.

**Remove the highest 1.** The numbers from 8 to 15 are the numbers from 0 to 7 with a 1 in front, so
each block repeats all the counts before it, plus 1:

```array
label: counts
values: 0 1 1 2 1 2 2 3 1 2 2 3 2 3 3 4
highlight: 8..15
caption: counts[8..15] is counts[0..7] with 1 added to each
```

```python
counts = [0]
while len(counts) <= n:
    counts += [c + 1 for c in counts]  # double the list
return counts[: n + 1]
```

## Variations: XOR tricks

Bit questions often turn on XOR (`^`) instead: a bit of `a ^ b` is 1 where `a` and `b` differ. Three
facts do most of the work:

- `a ^ a == 0`: a number cancels itself.
- `a ^ 0 == a`: 0 changes nothing.
- The order doesn't matter, so equal numbers cancel wherever they are in the list.

**Find the single unpaired number.** Every number in a list appears twice, except one. A set or a dict
finds it in O(n) space. XOR needs a single variable: the pairs cancel, and what remains is the answer.

```python
def unpaired(nums: list[int]) -> int:
    left = 0
    for x in nums:
        left ^= x
    return left
```

```grid
collabels: 2 1 0
rowlabels: 6 3 5 3 6 XOR
1 1 0
0 1 1
1 0 1
0 1 1
1 1 0
1 0 1
highlight: 2,0 2,2 5,0 5,2
caption: 6 ^ 3 ^ 5 ^ 3 ^ 6: each bit seen an even number of times becomes 0, leaving 5
```

O(n) time, O(1) space. It works whenever the others appear an **even** number of times. More on the
same idea:

- **The missing number.** A list holds 0 to n with one number left out. XOR all the numbers from 0 to
  n together with everything in the list: each number that's present cancels, and the missing one is
  left.
- **Two unpaired numbers, a and b.** XOR of everything gives `d = a ^ b`. Any 1 in `d` is a bit where
  they differ, and `d & -d` picks the lowest. Split the numbers by that bit: each half has its own
  unpaired number, and equal numbers always fall in the same half.
- **Every other number appears three times.** XOR no longer cancels them. Count the 1s in each bit
  position modulo 3 instead: what's left over is the single number's bits.
- **In how many bits do two numbers differ?** Count the 1s in `a ^ b`. That's called the Hamming
  distance, and it joins the two halves of this page.

## Pitfalls

- **`range(n)` instead of `range(n + 1)`.** The answer includes `n` itself.
- **Missing brackets**: `counts[i >> 1] + i & 1` is always 0 or 1. In Python, Java and C++ alike,
  arithmetic goes before the bitwise operators.
- **Comparisons with bits in Java and C++.** There `x & 1 == 0` means `x & (1 == 0)`, an error in
  Java and a silent bug in C++, so write `(x & 1) == 0`. Python reads it the way you meant.
- **Negative numbers.** Not a concern here, but `while x: x >>= 1` never ends for a negative number in
  Python, or with Java's `>>`: the sign bit keeps being copied in and `x` settles at -1. Java's `>>>`
  shifts in zeros instead.
