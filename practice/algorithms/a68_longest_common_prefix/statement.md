Given a list of strings `strs`, return the longest string that every string in the list starts
with. If the strings don't all share a first character, return the empty string `""`.

**Example 1**

```
Input:  strs = ["interview", "internet", "interval"]
Output: "inter"
```

All three agree on their first five characters and differ at the sixth (`v`, `n`, `v`).

```grid
collabels: 0 1 2 3 4 5 6 7 8
i n t e r v i e w
i n t e r n e t _
i n t e r v a l _
highlight: 0,5 1,5 2,5
caption: columns 0 to 4 match in every row; column 5 does not
```

**Example 2**

```
Input:  strs = ["stack", "queue", "heap"]
Output: ""
```

The first characters already differ.

**Example 3**

```
Input:  strs = ["prefix", "pre", "prefixes"]
Output: "pre"
```

A prefix can't be longer than the shortest string, and here the whole of `"pre"` is shared.

**Constraints**

- `1 <= len(strs) <= 200`
- `0 <= len(strs[i]) <= 200`
- Every string contains only lowercase English letters.
