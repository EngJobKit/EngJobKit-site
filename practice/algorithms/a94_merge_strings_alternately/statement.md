Given two strings `word1` and `word2`, build a new string by taking letters from them in turn: the
first letter of `word1`, then the first letter of `word2`, then the second letter of `word1`, and
so on. When one word runs out, add the rest of the other word to the end. Return the merged
string.

**Example 1**

```
Input:  word1 = "ace", word2 = "bdf"
Output: "abcdef"
```

The words have the same length, so the letters simply alternate.

```array
label: word1
values: a c e
---
label: word2
values: b d f
---
label: merged
values: a b c d e f
highlight: 0 2 4
caption: highlighted letters come from word1, the others from word2
```

**Example 2**

```
Input:  word1 = "hi", word2 = "there"
Output: "htihere"
```

After `h`, `t`, `i`, `h`, `word1` has run out, so the rest of `word2`, `"ere"`, goes on the end.

**Example 3**

```
Input:  word1 = "wxyz", word2 = "q"
Output: "wqxyz"
```

`word2` runs out after one letter, and `"xyz"` follows.

**Constraints**

- `1 <= len(word1), len(word2) <= 100`
- Both words consist of lowercase English letters.
