Given a string `s`, count how many of its substrings are palindromes. A palindrome reads the same
forwards and backwards, and a substring is a contiguous run of one or more characters.

Substrings are counted by position: two equal substrings that start or end at different places
both count.

**Example 1**

```
Input:  s = "tool"
Output: 5
```

The four single letters, plus `"oo"`.

**Example 2**

```
Input:  s = "level"
Output: 7
```

The five single letters, `"eve"` and `"level"`.

```array
label: s
values: l e v e l
highlight: 1..3
caption: "eve" sits in the middle of "level"; both are palindromes
```

**Example 3**

```
Input:  s = "aaaa"
Output: 10
```

Four copies of `"a"`, three of `"aa"`, two of `"aaa"` and one `"aaaa"`: each position counts.

**Constraints**

- `1 <= len(s) <= 2500`
- `s` consists of lowercase English letters.
