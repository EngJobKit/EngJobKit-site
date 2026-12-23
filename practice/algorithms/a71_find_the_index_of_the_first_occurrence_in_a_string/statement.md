Given two strings `haystack` and `needle`, return the index in `haystack` where the first
occurrence of `needle` begins, or `-1` if `needle` does not appear in `haystack` as a contiguous
substring.

**Example 1**

```
Input:  haystack = "banana", needle = "ana"
Output: 1
```

`"ana"` starts at index 1 and again at index 3. The first one counts.

```array
label: haystack
values: b a n a n a
highlight: 1..3
caption: the first "ana" starts at index 1 (the second, at 3, overlaps it)
```

**Example 2**

```
Input:  haystack = "mississippi", needle = "issip"
Output: 4
```

The `"issi"` at index 1 is followed by `s`, not `p`; the full `"issip"` starts at index 4.

**Example 3**

```
Input:  haystack = "abc", needle = "abcd"
Output: -1
```

A needle longer than the haystack can't appear in it.

**Constraints**

- `1 <= len(haystack), len(needle) <= 10^4`
- Both strings contain only lowercase English letters.
