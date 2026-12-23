Given an integer `num` from 1 to 3999, return it written as a Roman numeral.

Roman numerals use seven symbols:

| Symbol | I | V | X | L | C | D | M |
|---|---|---|---|---|---|---|---|
| Value | 1 | 5 | 10 | 50 | 100 | 500 | 1000 |

The standard form writes the number one decimal place at a time, from the thousands down to the
ones. Each place has a "one" symbol, a "five" symbol and the next place's "one" symbol (for the
tens: X, L and C), and its digit is written like this:

| Digit | Written as | Tens example |
|---|---|---|
| 1 to 3 | the one symbol, repeated | 30 = XXX |
| 4 | one symbol, then five symbol | 40 = XL |
| 5 to 8 | five symbol, then up to three one symbols | 70 = LXX |
| 9 | one symbol, then the next place's one symbol | 90 = XC |

A zero digit writes nothing. So subtraction appears only in the six pairs IV, IX, XL, XC, CD and
CM, and no symbol repeats more than three times in a row.

**Example 1**

```
Input:  num = 1776
Output: "MDCCLXXVI"
```

1000 is M, 700 is DCC, 70 is LXX and 6 is VI.

```array
label: num
values: 1000 700 70 6
indices: false
---
label: roman
values: M DCC LXX VI
indices: false
caption: each decimal place is written on its own, largest first
```

**Example 2**

```
Input:  num = 49
Output: "XLIX"
```

40 is XL and 9 is IX. `"IL"` is not allowed: subtraction is only ever one place's one symbol
before that place's five or ten symbol.

**Example 3**

```
Input:  num = 3608
Output: "MMMDCVIII"
```

The tens digit is zero, so nothing is written for it.

**Constraints**

- `1 <= num <= 3999`
