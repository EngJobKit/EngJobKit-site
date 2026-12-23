Given two strings `s` and `p`, return the starting index of every substring of `s` that is an
anagram of `p`: the same letters as `p`, each the same number of times, in any order. The indices
may be in any order.

**Example 1**

```
Input:  s = "torrotor", p = "rot"
Output: [0, 3, 5]
```

`"tor"` at 0, `"rot"` at 3 and `"tor"` at 5 are each made of one `r`, one `o` and one `t`.

```array
label: s
values: t o r r o t o r
highlight: 3..5
caption: "rot" at index 3; "tor" at 0 and at 5 are anagrams too
```

**Example 2**

```
Input:  s = "aaaa", p = "aa"
Output: [0, 1, 2]
```

Anagrams may overlap: every pair of neighboring letters is `"aa"`.

**Example 3**

```
Input:  s = "abc", p = "abcd"
Output: []
```

`p` is longer than `s`, so no substring of `s` can be an anagram of it.

**Constraints**

- `1 <= len(s), len(p) <= 10^5`
- `s` and `p` consist of lowercase English letters.
