`s` is a string of lowercase letters and the characters `(` and `)`. Remove as few parentheses as
possible so that what's left is valid, and return the result.

A string is valid when its parentheses pair up properly, ignoring the letters: each `(` is matched
with a `)` after it, each `)` with a `(` before it, and pairs never cross. A string with no
parentheses, including the empty string, is valid. The letters stay where they are, in their
order.

Often several results remove the same, smallest number of parentheses. Any of them is accepted.

**Example 1**

```
Input:  s = "ab)c(d)e"
Output: "abc(d)e"
```

The `)` at index 2 has no `(` before it, so it has to go. The other two pair up.

**Example 2**

```
Input:  s = "x(y(z)"
Output: "xy(z)"
```

There is one `(` too many, so one must be removed. Removing the other one gives `"x(yz)"`, which is
just as short and also accepted.

**Example 3**

```
Input:  s = ")("
Output: ""
```

Neither parenthesis can be matched, so both go. The empty string is valid.

**Constraints**

- `1 <= len(s) <= 10^5`
- Every character of `s` is a lowercase English letter, `(` or `)`.
