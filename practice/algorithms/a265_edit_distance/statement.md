Given two strings `word1` and `word2`, return the smallest number of edits that turn `word1` into
`word2`. One edit is one of:

- insert a letter anywhere,
- delete a letter,
- replace a letter with a different one.

**Example 1**

```
Input:  word1 = "cart", word2 = "march"
Output: 3
```

Replace `c` with `m`, replace `t` with `c`, then insert `h` at the end: `cart` → `mart` →
`marc` → `march`.

```grid
rowlabels: word1 word2
c a r t _
m a r c h
highlight: 0,0 1,0 0,3 1,3 0,4 1,4
caption: lined up: two replaced letters and one inserted; a and r stay
```

**Example 2**

```
Input:  word1 = "abc", word2 = ""
Output: 3
```

Delete all three letters.

**Example 3**

```
Input:  word1 = "stone", word2 = "tones"
Output: 2
```

Delete the first `s` and insert an `s` at the end. Replacing letters one by one would take 5
edits, since every position differs.

**Constraints**

- `0 <= len(word1), len(word2) <= 500`
- Both strings contain only lowercase English letters.
