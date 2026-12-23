You are given a list of single characters, `chars`. Compress it in place with run-length
encoding: split it into groups of consecutive equal characters, and replace each group by its
character, followed by the group's length if the length is more than 1. A length of 10 or more
takes several entries, one per digit: a group of 12 `"m"`s becomes `"m"`, `"1"`, `"2"`.

Write the compressed form into the **start of `chars` itself** and return its length `k`. What is
left in `chars` after the first `k` entries doesn't matter. Use only O(1) extra space.

The tests read `chars` after the call and check that its first `k` entries are the compressed
form, where `k` is the compressed length.

**Example 1**

```
Input:  chars = ["x", "x", "y", "z", "z", "z"]
Output: 5, and chars starts with ["x", "2", "y", "z", "3"]
```

The groups are `xx`, `y` and `zzz`. The single `y` gets no count.

```array
label: before
values: x x y z z z
highlight: 0 1 3 4 5
---
label: after
values: x 2 y z 3 z
dim: 5
caption: k = 5; the leftover z at index 5 is ignored
```

**Example 2**

```
Input:  chars = ["q"]
Output: 1, and chars starts with ["q"]
```

A single character stays as it is.

**Example 3**

```
Input:  chars = ["m", "m", "m", "m", "m", "m", "m", "m", "m", "m", "m", "m", "n", "n"]
Output: 5, and chars starts with ["m", "1", "2", "n", "2"]
```

Twelve `m`s become `"m", "1", "2"`: each digit of 12 takes its own entry.

**Constraints**

- `1 <= len(chars) <= 2000`
- Each `chars[i]` is one character: a lowercase or uppercase English letter, a digit or a symbol.
