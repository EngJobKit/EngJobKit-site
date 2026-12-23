Given a string `s`, decide whether it is a palindrome when only its letters and digits count.

To check, lower-case every letter and drop every character that is neither a letter nor a digit
(spaces, punctuation and other symbols). If what remains reads the same from left to right as from
right to left, return `True`; otherwise return `False`. When nothing remains, the empty string
counts as a palindrome.

**Example 1**

```
Input:  s = "Was it a car, or a cat, I saw?"
Output: True
```

Without spaces, commas and the question mark, and in lower case, it is `"wasitacaroracatisaw"`,
which is the same backwards.

**Example 2**

```
Input:  s = "Top 10 pot"
Output: False
```

The letters and digits are `"top10pot"`. Read backwards that is `"top01pot"`: digits count, and
the `1` and the `0` don't mirror each other.

```array
label: kept
values: t o p 1 0 p o t
highlight: 3 4
caption: the outer pairs match, but the middle pair is 1 and 0
```

**Example 3**

```
Input:  s = "?! "
Output: True
```

No letters or digits remain, and an empty string reads the same both ways.

**Constraints**

- `1 <= len(s) <= 2 * 10^5`
- `s` contains only printable ASCII characters.

**Follow-up:** can you do it with O(1) extra space, without building a cleaned copy of `s`?
