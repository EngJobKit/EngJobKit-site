`n` is an unsigned 32-bit integer: a whole number from 0 to 2^32 - 1 = 4,294,967,295. Return how
many of its bits are 1 when it is written in binary. (This count is also called the number's
*Hamming weight*.)

In Java and C++, `n` arrives as a 64-bit integer (`long` or `long long`) holding that unsigned
value, because the values from 2^31 up don't fit in a signed 32-bit `int`.

**Example 1**

```
Input:  n = 22
Output: 3
```

22 is 10110 in binary: three 1s.

```grid
collabels: 4 3 2 1 0
rowlabels: 22
1 0 1 1 0
highlight: 0,0 0,2 0,3
caption: bit positions count from 0 at the right
```

**Example 2**

```
Input:  n = 4096
Output: 1
```

4096 is 2^12, a 1 followed by twelve 0s.

**Example 3**

```
Input:  n = 4294967294
Output: 31
```

This is 2^32 - 2: all 32 bits are 1 except the last.

**Constraints**

- `0 <= n <= 2^32 - 1`

**Follow-up:** checking all 32 bits is easy. Can you write a loop that runs once per 1 bit
instead? And if this function were called millions of times, how would you speed it up?
