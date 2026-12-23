Given two integers `left <= right`, return the bitwise AND of every integer from `left` to `right`,
both included: `left & (left + 1) & ... & right`.

**Example 1**

```
Input:  left = 12, right = 15
Output: 12
```

12, 13, 14 and 15 are `1100`, `1101`, `1110` and `1111`. The two high bits are 1 in all four
numbers and the two low bits aren't, so the AND is `1100`.

**Example 2**

```
Input:  left = 9, right = 12
Output: 8
```

```grid
collabels: 3 2 1 0
rowlabels: 9 10 11 12 AND
1 0 0 1
1 0 1 0
1 0 1 1
1 1 0 0
1 0 0 0
highlight: 4,0
caption: only bit 3 is 1 in every number from 9 to 12, so the AND is 1000 = 8
```

**Example 3**

```
Input:  left = 7, right = 8
Output: 0
```

7 is `0111` and 8 is `1000`: they have no 1 bit in common.

**Constraints**

- `0 <= left <= right <= 2^31 - 1`
