`n` is an unsigned 32-bit integer, from 0 to 2^32 - 1 = 4,294,967,295. Write it in binary as
exactly 32 digits, with leading zeros, reverse the order of the digits, and return the number they
now spell. The result is also an unsigned 32-bit integer.

In Java and C++, `n` arrives as a 64-bit integer (`long` or `long long`) holding the unsigned value,
and the result is returned the same way, in the range 0 to 2^32 - 1. The values from 2^31 up don't
fit in a signed 32-bit `int`.

**Example 1**

```
Input:  n = 6
Output: 1610612736
```

6 is 110 in binary. As 32 digits that's 29 zeros and then 110; reversed, it's 011 followed by 29
zeros, which is 2^30 + 2^29 = 1,610,612,736.

```grid
rowlabels: n reversed
collabels: "31-24" "23-16" "15-8" "7-0"
00000000 00000000 00000000 00000110
01100000 00000000 00000000 00000000
highlight: 0,3 1,0
caption: the columns are bit positions, eight per column
```

**Example 2**

```
Input:  n = 1
Output: 2147483648
```

Bit 0 moves to bit 31: the answer is 2^31.

**Example 3**

```
Input:  n = 4294901760
Output: 65535
```

The 16 high bits are 1 and the 16 low bits are 0; reversed, it's the other way round.

**Constraints**

- `0 <= n <= 2^32 - 1`

**Follow-up:** if this function were called millions of times, how would you make it faster?
