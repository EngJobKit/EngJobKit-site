Implement `myAtoi(s)`, which reads a 32-bit signed integer from the start of the string `s`, the
way C's `atoi` does. Read `s` from left to right in these steps:

1. **Spaces.** Skip any leading space characters (`" "`).
2. **Sign.** If the next character is `"+"` or `"-"`, read it: it sets the sign. At most one sign
   is read. Without one, the number is positive.
3. **Digits.** Read digits until the first character that isn't a digit, or the end of the string.
   Leading zeros are allowed. Everything after the digits is ignored.
4. **No digits?** If step 3 read no digits, the result is `0`.
5. **Clamp.** If the number is below -2^31, return -2^31 (`-2147483648`); if it is above
   2^31 - 1, return 2^31 - 1 (`2147483647`).

Return the result.

**Example 1**

```
Input:  s = "   -0072 apples"
Output: -72
```

Skip three spaces, read the minus sign, read the digits `0072`, and stop at the space after them.

```array
label: s
values: _ _ _ - 0 0 7 2 _ a p p l e s
highlight: 3..7
dim: 8..14
caption: empty cells are spaces. The sign and digits are read; the rest is ignored
```

**Example 2**

```
Input:  s = "+15.9kg"
Output: 15
```

The `.` is not a digit, so reading stops there.

**Example 3**

```
Input:  s = "volume 11"
Output: 0
```

The first character after the (zero) leading spaces is `v`: no sign and no digits, so the result is
0. The `11` later on is never reached.

**Example 4**

```
Input:  s = "98765432100"
Output: 2147483647
```

98,765,432,100 is larger than 2^31 - 1, so it is clamped.

**Constraints**

- `0 <= len(s) <= 200`
- `s` contains English letters, digits, `" "`, `"+"`, `"-"` and `"."`.
- Solve it as if only 32-bit integers were available: don't rely on a wider type to hold a value
  that is out of range.
