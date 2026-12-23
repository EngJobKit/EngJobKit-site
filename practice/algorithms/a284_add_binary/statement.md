`a` and `b` are two non-negative whole numbers written in binary: strings made of the characters
`0` and `1`, with the most significant digit first. Return their sum, also as a binary string.

**Example 1**

```
Input:  a = "1011", b = "110"
Output: "10001"
```

In decimal, 11 + 6 = 17, which is 10001 in binary.

```grid
rowlabels: carry a b sum
collabels: 4 3 2 1 0
1 1 1 0 0
_ 1 0 1 1
_ _ 1 1 0
1 0 0 0 1
highlight: 3,0 3,1 3,2 3,3 3,4
caption: column by column from the right; the top row is the carry into each column
```

**Example 2**

```
Input:  a = "1111", b = "1"
Output: "10000"
```

The carry runs through every digit, and the sum is one digit longer than either input.

**Example 3**

```
Input:  a = "0", b = "0"
Output: "0"
```

**Constraints**

- `1 <= len(a), len(b) <= 10^4`
- `a` and `b` contain only the characters `0` and `1`.
- Neither has leading zeros, except the number zero itself, which is `"0"`.
