Given three strings `s1`, `s2` and `s3`, return `True` if `s3` is an interleaving of `s1` and `s2`,
and `False` otherwise.

`s3` is an interleaving of `s1` and `s2` if its letters can be split into two groups, keeping
their positions, so that one group reads `s1` from left to right and the other reads `s2`. Think
of shuffling two decks of cards together: each deck keeps its own order, but the decks can mix in
any way.

**Example 1**

```
Input:  s1 = "abc", s2 = "xy", s3 = "axbyc"
Output: True
```

The letters at positions 0, 2 and 4 read `"abc"`, and the others read `"xy"`.

```array
label: s3
values: a x b y c
highlight: 0 2 4
caption: highlighted letters come from s1, the others from s2
```

**Example 2**

```
Input:  s1 = "aab", s2 = "aac", s3 = "aacaab"
Output: True
```

Take all of `s2` first, then all of `s1`. Taking the first two `a`s from `s1` instead leads to a
dead end at the `c`.

**Example 3**

```
Input:  s1 = "ab", s2 = "cd", s3 = "adcb"
Output: False
```

The `d` comes before the `c` in `s3`, but `s2` needs them in the other order.

**Example 4**

```
Input:  s1 = "", s2 = "q", s3 = "q"
Output: True
```

An empty string fits into any interleaving.

**Constraints**

- `0 <= len(s1), len(s2) <= 100`
- `0 <= len(s3) <= 200`
- All three strings contain only lowercase English letters.

**Follow-up:** can you solve it with only O(len(s2)) extra memory?
