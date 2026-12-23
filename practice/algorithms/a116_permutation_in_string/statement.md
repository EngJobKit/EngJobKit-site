Given two strings `s1` and `s2`, return `true` if some substring of `s2` is a permutation of
`s1`: it has the same letters as `s1`, each the same number of times, in any order. Otherwise
return `false`.

**Example 1**

```
Input:  s1 = "tea", s2 = "seatbelt"
Output: true
```

`s2[1..3]` is `"eat"`: one `t`, one `e` and one `a`, like `"tea"`.

```array
label: s2
values: s e a t b e l t
highlight: 1..3
caption: "eat" is a rearrangement of "tea"
```

**Example 2**

```
Input:  s1 = "noon", s2 = "onion"
Output: false
```

`"onion"` holds two `o`s and two `n`s, but never within four letters in a row: `"onio"` and
`"nion"` each have an `i` in place of one of them.

**Example 3**

```
Input:  s1 = "stop", s2 = "post"
Output: true
```

A substring can be the whole of `s2`, and `"post"` is a rearrangement of `"stop"`.

**Constraints**

- `1 <= len(s1), len(s2) <= 10^5`
- `s1` and `s2` consist of lowercase English letters.
