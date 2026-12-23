Given a string `s` made of words and spaces, return the length of its last word.

A word is a maximal run of non-space characters: it can't be extended left or right without
including a space or running off the string. Spaces may appear anywhere, including several in a
row, at the start and at the end.

**Example 1**

```
Input:  s = "practice makes perfect"
Output: 7
```

The last word is `"perfect"`.

**Example 2**

```
Input:  s = "  open the window   "
Output: 6
```

The spaces at the end don't form a word, so the last word is `"window"`.

```array
label: s
values: _ _ o p e n _ t h e _ w i n d o w _ _ _
highlight: 11..16
dim: 17..19
caption: empty cells are spaces. The last word, "window", ends before the trailing ones
```

**Example 3**

```
Input:  s = "hello"
Output: 5
```

A string with no spaces is one word.

**Constraints**

- `1 <= len(s) <= 10^4`
- `s` contains only English letters and spaces.
- `s` contains at least one word.
