Given two strings `s` and `t`, return `True` if `s` is a **subsequence** of `t`, and `False`
otherwise.

A subsequence of `t` is what's left after deleting any number of its characters (possibly none)
without changing the order of the rest. So the characters of `s` must all appear in `t`, in the
same order, but not necessarily next to each other.

**Example 1**

```
Input:  s = "dot", t = "dragonfruit"
Output: True
```

Keep the `d`, the `o` and the final `t` of `"dragonfruit"`, delete the rest, and `"dot"` is left.

```array
label: t
values: d r a g o n f r u i t
highlight: 0 4 10
caption: "dot" appears in order inside "dragonfruit"
```

**Example 2**

```
Input:  s = "fog", t = "dragonfruit"
Output: False
```

Every letter of `"fog"` is in `"dragonfruit"`, but the only `o` and the only `g` come before the
`f`. Deleting characters can't reorder the rest.

**Example 3**

```
Input:  s = "", t = "kiwi"
Output: True
```

Deleting every character of `t` leaves the empty string, so it is a subsequence of any string.

**Constraints**

- `0 <= len(s) <= 1000`
- `0 <= len(t) <= 10^5`
- `s` and `t` contain only lowercase English letters.

**Follow-up:** suppose `t` stays the same and you must check a very large number of different
strings `s` against it. How would you change the approach?
