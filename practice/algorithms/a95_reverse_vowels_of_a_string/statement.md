Given a string `s`, reverse the order of its vowels and leave every other character where it is.
Return the resulting string.

The vowels are `a`, `e`, `i`, `o` and `u`, in lowercase or uppercase. A vowel keeps its case
when it moves; `y` is not a vowel.

**Example 1**

```
Input:  s = "education"
Output: "odicatuen"
```

The vowels, in order, are `e u a i o`. Reversed, they are `o i a u e`, and they go back into the
same five positions.

```array
label: s
values: e d u c a t i o n
highlight: 0 2 4 6 7
---
label: result
values: o d i c a t u e n
highlight: 0 2 4 6 7
caption: the consonants stay put; the vowels fill the same slots in reverse
```

**Example 2**

```
Input:  s = "Rhythm"
Output: "Rhythm"
```

There are no vowels, so nothing moves.

**Example 3**

```
Input:  s = "Ice cream"
Output: "ace creIm"
```

The vowels are `I e e a`. Reversed, the `a` goes first and the capital `I` lands where the `a`
was. The space stays where it is.

**Constraints**

- `1 <= len(s) <= 3 × 10^5`
- `s` consists of printable ASCII characters.
