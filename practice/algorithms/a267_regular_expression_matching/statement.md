Write a matcher for a tiny regular expression language. Given a string `s` and a pattern `p`,
return whether the pattern matches **all** of `s` (not just part of it). The pattern is made of:

- a lowercase letter, which matches exactly that letter;
- `.`, which matches any one character;
- `*`, which means "zero or more copies of the element just before it". `b*` matches `""`,
  `"b"`, `"bb"` and so on, and `.*` matches any string at all.

**Example 1**

```
Input:  s = "abbbc", p = "ab*c"
Output: true
```

`b*` takes the three `b`s.

```array
label: s
values: a b b b c
highlight: 1..3
caption: a, then b* covers "bbb", then c
```

**Example 2**

```
Input:  s = "abcd", p = "ab*c"
Output: false
```

The pattern matches `"abc"`, but nothing in it can match the final `d`, and the match has to
cover the whole string.

**Example 3**

```
Input:  s = "", p = "q*r*"
Output: true
```

Both stars take zero copies, so the pattern matches the empty string.

**Example 4**

```
Input:  s = "aaa", p = "a*aa"
Output: true
```

`a*` must take exactly one `a`, leaving two for the `aa` after it. Taking all three, as a greedy
match would, leaves nothing for them.

**Constraints**

- `0 <= len(s) <= 500` and `0 <= len(p) <= 500`
- `s` contains only lowercase English letters.
- `p` contains only lowercase English letters, `.` and `*`.
- Every `*` comes right after a letter or a `.`: the pattern never starts with `*` and never has
  two stars in a row.
