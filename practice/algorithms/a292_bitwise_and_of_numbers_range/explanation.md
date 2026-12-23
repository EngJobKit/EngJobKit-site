## Understand the problem

A bit of the answer is 1 only if it is 1 in **every** number from `left` to `right`; a single 0
anywhere in that column clears it. Writing the range out, one number per row, shows what
survives. Here is 26 to 30:

```grid
collabels: 4 3 2 1 0
rowlabels: 26 27 28 29 30 AND
1 1 0 1 0
1 1 0 1 1
1 1 1 0 0
1 1 1 0 1
1 1 1 1 0
1 1 0 0 0
highlight: 5,0 5,1
caption: bits 4 and 3 are 1 all the way down; every lower column has a 0 somewhere
```

The answer is 24, `11000`. The low columns change as we count, bit 0 every step, bit 1 every two
steps, and so on, so they're the first to pick up a 0. The high columns stay put.

Cases worth checking:

- **`left == right`**: the answer is the number itself.
- **`left == 0`**: 0 is in the range, so the answer is 0.
- **The range crosses a power of two** (7 to 8, or 1 to 2): the numbers on either side share no 1
  bit, and the answer is 0.
- **`right = 2^31 - 1`**, the largest allowed value.

## Brute force: AND every number

```python
def range_and_by_looping(left: int, right: int) -> int:
    result = left
    for x in range(left + 1, right + 1):
        result &= x
        if result == 0:  # nothing can bring a bit back
            break
    return result
```

That's **O(right - left)**, and the range can hold over two billion numbers. The early stop helps
when the range crosses a power of two, because the result soon reaches 0. It doesn't help on 2^30
to 2^31 - 1: every one of those billion numbers has bit 30 set, the result never drops below 2^30,
and the loop runs to the end. The time-limited tests are ranges like that. With values up to
2^31, the [input size](#/algo/learn/complexity/input-size-tells-you-the-target) says the answer
should take time proportional to the number of bits, not the number of values.

## The key insight: the answer is the common prefix

Compare `left` and `right` from the top bit down. They agree on some prefix, then differ at some
bit `k`. Since `left < right`, `left` has a 0 there and `right` a 1.

**The prefix survives.** Every number between `left` and `right` starts with the same prefix,
because a number with a different prefix would be smaller than `left` or bigger than `right`. So
those bits are the same in every row of the AND.

**Everything from bit `k` down is cleared.** The range contains the number "prefix, 0, then all
1s": it's at least `left` (same prefix and a 0 at bit `k`, and nothing beats all 1s below) and
below `right`. It also contains the next number, "prefix, 1, then all 0s". Between them, every bit
from `k` down is 0 in one or the other, so the AND clears them all. For 26 to 30, those two numbers
are 27 (`11011`) and 28 (`11100`).

So the answer is the shared prefix followed by zeros. To find it, drop the last bit of both
numbers until they're equal, counting the drops:

```grid
collabels: 4 3 2 1 0
rowlabels: "left = 26" "right = 30"
1 1 0 1 0
1 1 1 1 0
caption: 26 and 30 differ, so drop the last bit of both (shift right)
---
collabels: 4 3 2 1 0
rowlabels: "left = 26" "right = 30"
1 1 0 1 0
1 1 1 1 0
dim: 0,4 1,4
caption: one shift: 13 (1101) and 15 (1111) still differ
---
collabels: 4 3 2 1 0
rowlabels: "left = 26" "right = 30"
1 1 0 1 0
1 1 1 1 0
dim: 0,3 0,4 1,3 1,4
caption: two shifts: 6 (110) and 7 (111) still differ
---
collabels: 4 3 2 1 0
rowlabels: "left = 26" "right = 30"
1 1 0 1 0
1 1 1 1 0
dim: 0,2 0,3 0,4 1,2 1,3 1,4
highlight: 0,0 0,1 1,0 1,1
caption: three shifts: both are 3 (11), the common prefix. 3 << 3 = 24
```

Each shift removes one bit, so this takes at most 31 steps for 31-bit numbers, however large the
range.

## The solution

```solution
```

**Why it works.** Shifting both numbers right keeps exactly their top bits, and the two become
equal precisely when the bits still in place are the shared prefix. Shifting back left fills the
dropped positions with 0s, which is what the AND makes of them. When `left == right` from the
start, the loop doesn't run and the number comes back unchanged; with `left == 0`, the prefix is
empty and the result is 0.

## Complexity

- **Time: O(log right)**: one step per bit, at most 31.
- **Space: O(1)**.

Against up to 2^31 steps for the loop, that's the difference between microseconds and minutes.

## Another way: clear `right`'s lowest bits

`x & (x - 1)` clears the lowest 1 bit of `x` (see
[bit manipulation](#/algo/learn/data-structures/bit-manipulation)). While `right > left`, both
`right` and `right - 1` are in the range, so ANDing them can't lose a bit of the answer. Each step
drops `right`'s lowest 1. The 1s below the prefix go one by one, and once the 1 at the first
differing bit is gone, `right` is at most `left` and holds only the prefix.

```python
def range_and_clearing_bits(left: int, right: int) -> int:
    while right > left:
        right &= right - 1  # drop right's lowest 1
    return right
```

```grid
collabels: 4 3 2 1 0
rowlabels: "right = 30" "then 28" "then 24" "left = 26"
1 1 1 1 0
1 1 1 0 0
1 1 0 0 0
1 1 0 1 0
highlight: 2,0 2,1
caption: 24 is no more than left = 26, so the loop stops: 24 is the answer
```

It also takes at most one step per bit, and often fewer: one per 1 bit of `right` below the
prefix. In Python there's a third, loop-free way: the bits from the highest differing one down are
`(left ^ right).bit_length()` in number, so `left >> n << n` with that `n` clears them.

## Pitfalls and variations

- **Looping, even with the early stop.** It looks fine on small tests and times out on a range
  like 2^30 to 2^31 - 1 whose AND isn't 0. Say why before writing it, then
  [move on](#/algo/learn/approach/brute-force-first).
- **Overflow in the loop.** In Java or C++, `for (int x = left; x <= right; x++)` with
  `right = 2^31 - 1` never ends: `x++` wraps around to a negative number instead of passing
  `right`. The bit solution never adds, so it can't overflow.
- **Returning `left` without shifting back.** The loop leaves the prefix in the low bits; it has
  to go back up by `shift`.
- **Variation: bitwise OR of a range.** The opposite: the common prefix, then all 1s from the first
  differing bit down, because "prefix, 0, then all 1s" is in the range.
- **Variation: XOR of 0 to n.** It repeats with period 4: `n`, 1, `n + 1`, 0 for `n % 4` equal to
  0, 1, 2 and 3, and the XOR of a range is the XOR of two such prefixes.

More bit puzzles in the same set: [Minimum Flips to Make a OR b Equal to c](#/algo/problem/a293_minimum_flips_to_make_a_or_b_equal_to_c)
works one bit column at a time, and [Counting Bits](#/algo/problem/a55_counting_bits) reuses
`x & (x - 1)`.
