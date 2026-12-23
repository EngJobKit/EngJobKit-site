Given a string `s`, return its words in reverse order, joined by single spaces.

A word is a maximal run of non-space characters. `s` may have spaces at the start, at the end and
several in a row between words; the answer has none of those: exactly one space between
neighbouring words, and no space at either end. The words themselves are not changed.

**Example 1**

```
Input:  s = "practice makes progress"
Output: "progress makes practice"
```

**Example 2**

```
Input:  s = "   rain   on the   roof  "
Output: "roof the on rain"
```

The extra spaces disappear: one space between words, none at the ends.

```array
label: s
values: _ _ _ rain _ _ _ on _ the _ _ _ roof _ _
indices: false
caption: empty cells are spaces; each word is shown in a single cell
---
label: answer
values: roof _ the _ on _ rain
indices: false
```

**Example 3**

```
Input:  s = "solo"
Output: "solo"
```

One word reversed is the same word.

**Constraints**

- `1 <= len(s) <= 10^4`
- `s` contains English letters (upper and lower case), digits and spaces.
- `s` contains at least one word.

**Follow-up:** if strings could be changed in place (as a character array in some languages),
could you do it with O(1) extra space?
