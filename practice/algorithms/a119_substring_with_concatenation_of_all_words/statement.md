You are given a string `s` and a list `words` of strings that all have the **same length**. A
*concatenation* of `words` is a string made by joining every word of the list end to end, each
exactly once, in any order. If a word appears twice in `words`, it appears twice in the
concatenation.

Return the starting index of every substring of `s` that is a concatenation of `words`. The
indices may be in any order.

**Example 1**

```
Input:  s = "dogcatcatdog", words = ["cat", "dog"]
Output: [0, 6]
```

`"dogcat"` starts at 0 and `"catdog"` at 6. `"catcat"` at 3 has two `cat`s and no `dog`.

**Example 2**

```
Input:  s = "abababab", words = ["ab", "ba"]
Output: []
```

Every substring of length 4 splits into `"ab", "ab"` or `"ba", "ba"`, never one of each.

**Example 3**

```
Input:  s = "inkpenpeninkpen", words = ["pen", "ink", "pen"]
Output: [0, 3, 6]
```

`words` holds `pen` twice, so a match needs two `pen`s and one `ink`: `"inkpenpen"`,
`"penpenink"` and `"peninkpen"`. Matches may overlap.

```array
label: s
values: ink pen pen ink pen
indices: false
highlight: 0..2
caption: the match at 0; the ones at 3 and 6 are the same window moved one word
```

**Constraints**

- `1 <= len(s) <= 10^4`
- `1 <= len(words) <= 5000`
- `1 <= len(words[i]) <= 30`, and every word has the same length
- `s` and the words consist of lowercase English letters.
