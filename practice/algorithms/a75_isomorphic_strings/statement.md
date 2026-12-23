Two strings `s` and `t` of the same length are **isomorphic** if `t` can be made from `s` by
renaming characters: every occurrence of a character is replaced by the same character, and two
different characters are never replaced by the same one. A character may also be "renamed" to
itself.

Return `True` if `s` and `t` are isomorphic, and `False` otherwise.

**Example 1**

```
Input:  s = "noon", t = "abba"
Output: True
```

Rename n to a and o to b.

```grid
rowlabels: s t
n o o n
a b b a
highlight: 0,0 0,3 1,0 1,3
caption: both n's become a, both o's become b
```

**Example 2**

```
Input:  s = "seen", t = "sean"
Output: False
```

The first e would have to become e and the second one a, but every e must be renamed the same way.

**Example 3**

```
Input:  s = "dog", t = "egg"
Output: False
```

o and g would both have to become g, and two different characters can't share a new name.

**Example 4**

```
Input:  s = "a+b=b+a", t = "x*y-y*x"
Output: True
```

Any character can be renamed, not only letters: a to x, `+` to `*`, b to y and `=` to `-`.

**Constraints**

- `1 <= len(s) <= 5 × 10^4`
- `len(t) == len(s)`
- `s` and `t` consist of printable ASCII characters (letters, digits, punctuation and spaces).
