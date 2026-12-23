You are given a string `s` made of the characters `(`, `)` and `*`. Each `*` is a wildcard: you
may treat it as `(`, as `)`, or as nothing at all, and each `*` can be chosen separately.

Return `True` if some choice for the wildcards makes `s` a balanced string of parentheses, and
`False` otherwise. Balanced means every `(` is closed by a `)` somewhere after it, and every `)`
closes a `(` somewhere before it. An empty string counts as balanced.

**Example 1**

```
Input:  s = "(*()"
Output: True
```

Treat the `*` as `)` to get `"()()"`.

**Example 2**

```
Input:  s = "*())"
Output: True
```

Treat the `*` as `(` to get `"(())"`.

**Example 3**

```
Input:  s = "())*"
Output: False
```

The `)` at index 2 has nothing left to close, and the only wildcard comes after it, too late to
help.

```array
label: s
values: ( ) ) *
highlight: 2
caption: index 2 closes a ( that doesn't exist
```

**Constraints**

- `1 <= len(s) <= 10^4`
- Every character of `s` is `(`, `)` or `*`.
