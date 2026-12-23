A non-negative integer is given as the array `digits`, one decimal digit per element, most
significant digit first. Add one to the integer and return the result in the same form.

The number has no leading zeros, except for the number zero itself, which is `[0]`. It can have
up to 10,000 digits, far more than a 64-bit integer holds.

**Example 1**

```
Input:  digits = [4, 3, 7]
Output: [4, 3, 8]
```

437 + 1 = 438: only the last digit changes.

**Example 2**

```
Input:  digits = [2, 9, 9]
Output: [3, 0, 0]
```

299 + 1 = 300. Each 9 at the end turns into 0 and passes a carry to the left, until the 2
absorbs it.

```array
label: digits
values: 2 9 9
pointers: i=2
highlight: 1 2
caption: the trailing 9s become 0s, and the 2 becomes 3
```

**Example 3**

```
Input:  digits = [9, 9]
Output: [1, 0, 0]
```

99 + 1 = 100: the carry runs off the front, and the result is one digit longer.

**Constraints**

- `1 <= len(digits) <= 10^4`
- `0 <= digits[i] <= 9`
- `digits` has no leading zeros, except for `[0]`.
