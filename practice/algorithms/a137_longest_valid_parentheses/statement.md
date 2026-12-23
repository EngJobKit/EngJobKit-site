`s` is a string of `(` and `)` characters. Return the length of its longest substring (a run of
consecutive characters) that is a valid parentheses string.

A string is valid when its parentheses pair up properly: each `(` is matched with a `)` after it,
each `)` with a `(` before it, and pairs can sit inside each other or side by side, but never
cross. Equivalently: reading from left to right, there are never more `)` than `(` so far, and the
two counts are equal at the end. If no substring is valid, return 0.

**Example 1**

```
Input:  s = "())(())"
Output: 4
```

The `(())` at the end is valid and 4 long. The `()` at the start is valid too, but the `)` after it
has no partner, so the two can't join.

**Example 2**

```
Input:  s = ")(()())("
Output: 6
```

`(()())`, from index 1 to index 6, is valid. The `)` at the start and the `(` at the end have no
partner.

```array
label: s
values: ) ( ( ) ( ) ) (
highlight: 1..6
caption: the longest valid substring, 6 characters
```

**Example 3**

```
Input:  s = "()(()"
Output: 2
```

`()` appears twice, but the `(` at index 2 is never closed, so it separates them.

**Constraints**

- `0 <= len(s) <= 3 * 10^4`
- Every character of `s` is `(` or `)`.
