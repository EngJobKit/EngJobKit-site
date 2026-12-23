A string has been compressed with one rule: `k[text]` stands for `text` written `k` times in a
row. The `text` inside the brackets can contain compressed parts of its own, and letters can also
appear outside any brackets.

Given the compressed string `s`, return the decoded string.

**Example 1**

```
Input:  s = "3[ab]c"
Output: "abababc"
```

`ab` three times, then the `c` that stands outside the brackets.

**Example 2**

```
Input:  s = "2[x3[y]]z"
Output: "xyyyxyyyz"
```

The inner part decodes first: `3[y]` is `yyy`, so the outer group is `xyyy`, written twice.

**Example 3**

```
Input:  s = "ab12[c]"
Output: "abcccccccccccc"
```

A count can have more than one digit: twelve `c`s follow `ab`.

**Constraints**

- `1 <= len(s) <= 10^4`
- `s` contains only lowercase English letters, digits, `[` and `]`.
- `s` is valid: digits only appear as counts, every count is between 1 and 300 and is followed
  directly by `[`, and the brackets balance.
- Brackets nest at most 1,000 deep.
- The decoded string has at most `10^5` characters.
