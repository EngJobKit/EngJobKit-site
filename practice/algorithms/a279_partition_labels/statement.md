You are given a string `s` of lowercase letters. Cut it into as many pieces as possible, so that
no letter appears in more than one piece. The pieces keep their order and, joined back together,
give `s` again.

Return the lengths of the pieces, from left to right.

**Example 1**

```
Input:  s = "abacdcdeff"
Output: [3, 4, 1, 2]
```

The pieces are `"aba"`, `"cdcd"`, `"e"` and `"ff"`. Each letter lives in one piece. Cutting
`"aba"` any shorter would split the two `a`s.

```array
label: s
values: a b a c d c d e f f
highlight: 0..2 7
caption: "aba" | "cdcd" | "e" | "ff" (every other piece shaded)
```

**Example 2**

```
Input:  s = "racecar"
Output: [7]
```

The first letter, `r`, is also the last, so the whole string has to stay in one piece.

**Example 3**

```
Input:  s = "abc"
Output: [1, 1, 1]
```

No letter repeats, so every letter can be a piece on its own.

**Constraints**

- `1 <= len(s) <= 10^5`
- `s` holds only lowercase English letters.
