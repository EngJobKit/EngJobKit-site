The strings `s` and `t` are keystrokes typed into two empty text boxes. A letter types itself, and
`#` is the backspace key: it deletes the character just before the cursor. Pressing backspace in an
empty box does nothing.

Return `True` if the two boxes end up holding the same text, and `False` otherwise.

**Example 1**

```
Input:  s = "cat#r", t = "car"
Output: True
```

In `s`, the `#` deletes the `t`, and then `r` is typed: both boxes hold `"car"`.

```array
label: s
values: c a t # r
dim: 2 3
caption: the # deletes the t before it, leaving "car"
```

**Example 2**

```
Input:  s = "go##od", t = "o#d"
Output: False
```

`s` types `go`, deletes both letters, then types `od`. `t` types `o`, deletes it, then types `d`.
The boxes hold `"od"` and `"d"`.

**Example 3**

```
Input:  s = "#a#", t = "b##"
Output: True
```

Backspace in an empty box does nothing, so both boxes end up empty.

**Constraints**

- `1 <= len(s), len(t) <= 5 * 10^4`
- `s` and `t` contain only lowercase English letters and `#`.

**Follow-up:** can you solve it in O(n) time and O(1) extra space, without building either text?
