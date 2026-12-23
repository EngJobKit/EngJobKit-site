Roman numerals are built from seven symbols:

| Symbol | I | V | X | L | C | D | M |
|---|---|---|---|---|---|---|---|
| Value | 1 | 5 | 10 | 50 | 100 | 500 | 1000 |

A numeral is usually written from its largest symbols to its smallest, and its value is the sum
of its symbols: `XVI` is 10 + 5 + 1 = 16, and `MMX` is 2010. Six exceptions write the 4s and 9s
with a smaller symbol placed just before a larger one, which subtracts it:

| Pair | IV | IX | XL | XC | CD | CM |
|---|---|---|---|---|---|---|
| Value | 4 | 9 | 40 | 90 | 400 | 900 |

Given a valid Roman numeral `s`, return the integer it stands for.

**Example 1**

```
Input:  s = "XXVII"
Output: 27
```

XX is 20, V is 5 and II is 2.

**Example 2**

```
Input:  s = "CDXLIV"
Output: 444
```

The numeral is three subtractive pairs in a row: CD (400), XL (40) and IV (4).

**Example 3**

```
Input:  s = "MCMLXXXIV"
Output: 1984
```

```array
label: s
values: M CM L XXX IV
indices: false
highlight: 1 4
---
label: value
values: 1000 900 50 30 4
indices: false
highlight: 1 4
caption: 1000 + 900 + 50 + 30 + 4 = 1984; CM and IV are subtractive pairs
```

**Constraints**

- `1 <= len(s) <= 15`
- `s` contains only the characters `I`, `V`, `X`, `L`, `C`, `D` and `M`.
- `s` is a valid Roman numeral for a number from 1 to 3999: subtraction appears only in the six
  pairs above, and no symbol repeats more than three times in a row.
