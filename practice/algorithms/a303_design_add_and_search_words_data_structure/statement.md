Build a word list that can answer searches with a wildcard. Implement the class
`WordDictionary`:

- `WordDictionary()` creates an empty dictionary.
- `addWord(word)` adds `word`. Adding a word that is already there changes nothing.
- `search(word)` returns `True` if some added word matches `word`, and `False` otherwise. The
  search may contain dots, and a `.` matches any **one** letter. Every other character must match
  exactly, and the whole word must match, so the lengths are equal: `"c.t"` matches `cat` and
  `cut`, but not `cart` or `ca`.

Each test makes a sequence of calls on one new `WordDictionary` and checks what every call
returns. In the examples, `->` shows a call's result; the other calls return nothing.

**Example 1**

```
WordDictionary()
addWord("rope")
addWord("ripe")
addWord("rip")
search("rip")   -> True
search("r.pe")  -> True
search("ro.")   -> False
search(".i.")   -> True
```

`r.pe` matches both `rope` and `ripe`. `ro.` asks for a three-letter word that starts with `ro`,
and `rope` has four letters. `.i.` matches `rip`.

**Example 2**

```
WordDictionary()
search("a")     -> False
addWord("at")
search(".")     -> False
search(".t")    -> True
search("..")    -> True
search("at.")   -> False
```

Nothing matches before a word is added. A dot stands for exactly one letter, so neither `.` nor
`at.` matches the two-letter `at`.

**Constraints**

- `1 <= len(word) <= 25`
- `addWord` gets lowercase English letters. `search` gets lowercase English letters and at most
  two dots.
- At most `10^4` calls in total.
