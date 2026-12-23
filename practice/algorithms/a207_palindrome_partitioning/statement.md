Cut a string `s` into pieces so that every piece is a palindrome: it reads the same forwards and
backwards. Return every way to do it. Each way is a list of the pieces in the order they appear
in `s`, so that joining them gives back `s`.

A single letter is a palindrome, so cutting `s` into its letters always works and there is at
least one answer. Return the ways in any order, but keep the pieces inside each one in order.

**Example 1**

```
Input:  s = "abba"
Output: [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]]
```

Besides the single letters, the palindromes in `"abba"` are `"bb"` and the whole string. `"ab"`
and `"abb"` are not, so no answer starts with them.

```array
values: a b b a
indices: false
caption: four single letters
---
values: a bb a
indices: false
caption: "bb" reads the same both ways
---
values: abba
indices: false
caption: and so does the whole string
```

**Example 2**

```
Input:  s = "aabcb"
Output: [["a", "a", "b", "c", "b"], ["aa", "b", "c", "b"], ["a", "a", "bcb"], ["aa", "bcb"]]
```

`"aa"` and `"bcb"` can each be kept whole or cut into letters, independently: 2 × 2 = 4 ways.

**Example 3**

```
Input:  s = "z"
Output: [["z"]]
```

**Constraints**

- `1 <= len(s) <= 16`
- `s` holds only lowercase English letters.
- No test has more than 1,100 ways in its answer.
