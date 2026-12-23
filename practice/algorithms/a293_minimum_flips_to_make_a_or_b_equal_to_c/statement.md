You have three non-negative integers `a`, `b` and `c`. A flip changes a single bit of `a` or of `b`,
from 0 to 1 or from 1 to 0. Bits of `c` can't be changed.

Return the fewest flips that make `a | b` (bitwise OR) equal to `c`.

**Example 1**

```
Input:  a = 10, b = 3, c = 6
Output: 3
```

```grid
collabels: 3 2 1 0
rowlabels: "a = 10" "b = 3" "c = 6" flips
1 0 1 0
0 0 1 1
0 1 1 0
1 1 0 1
highlight: 0,0 1,1 1,3
caption: clear bit 3 of a, set bit 2 of either one, clear bit 0 of b: 3 flips
```

After the flips, `a = 0010` and `b = 0110` (or `a = 0110` and `b = 0010`), and `a | b = 0110 = 6`.

**Example 2**

```
Input:  a = 5, b = 5, c = 2
Output: 5
```

`a` and `b` are both `101`, and `c` is `010`. Bits 2 and 0 must be 0 in both numbers, which takes
two flips each, and bit 1 needs one flip.

**Example 3**

```
Input:  a = 8, b = 1, c = 9
Output: 0
```

`1000 | 0001` is already `1001`.

**Constraints**

- `0 <= a, b, c <= 10^9`
