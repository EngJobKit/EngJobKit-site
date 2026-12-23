Given two strings `s` and `t`, return the number of different ways to pick letters of `s`, in
their original order, that spell `t`.

In other words, count the subsequences of `s` equal to `t`, where two subsequences are different
if they use a different set of positions in `s`, even when they spell the same thing.

**Example 1**

```
Input:  s = "banana", t = "ban"
Output: 3
```

The `b` is position 0. The `a` and `n` can be positions 1 and 2, 1 and 4, or 3 and 4.

```array
label: s
values: b a n a n a
highlight: 0 1 2
---
label: s
values: b a n a n a
highlight: 0 1 4
---
label: s
values: b a n a n a
highlight: 0 3 4
caption: the three ways to pick "ban"
```

**Example 2**

```
Input:  s = "aaaa", t = "aa"
Output: 6
```

Any 2 of the 4 positions: 4 × 3 / 2 = 6 ways.

**Example 3**

```
Input:  s = "abc", t = "abcd"
Output: 0
```

`t` is longer than `s`.

**Example 4**

```
Input:  s = "dog", t = "god"
Output: 0
```

All the letters are there, but not in the right order.

**Constraints**

- `1 <= len(s), len(t) <= 1000`
- `s` and `t` contain only lowercase English letters.
- The answer fits in a 32-bit signed integer.
