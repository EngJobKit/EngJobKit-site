Say that a string `t` **divides** a string `s` when `s` is `t` written one or more times in a row:
`"ab"` divides `"ababab"`, but `"ab"` doesn't divide `"aba"`.

Given two strings `str1` and `str2`, return the longest string that divides both of them, or the
empty string `""` if no string does.

**Example 1**

```
Input:  str1 = "XYXYXY", str2 = "XYXY"
Output: "XY"
```

`"XY"` three times is `str1` and twice is `str2`. `"XYXY"` divides `str2` but not `str1`.

```array
label: str1
values: X Y X Y X Y
highlight: 0 1 4 5
---
label: str2
values: X Y X Y
highlight: 0 1
caption: both strings are copies of "XY"
```

**Example 2**

```
Input:  str1 = "HOPHOPHOPHOP", str2 = "HOPHOP"
Output: "HOPHOP"
```

`"HOP"` divides both, but so does the longer `"HOPHOP"`: twice is `str1` and once is `str2`.

**Example 3**

```
Input:  str1 = "ABAB", str2 = "ABA"
Output: ""
```

The only string that divides `str2` is `"ABA"` itself, and it doesn't divide `str1`.

**Constraints**

- `1 <= len(str1), len(str2) <= 1000`
- Both strings consist of uppercase English letters.
