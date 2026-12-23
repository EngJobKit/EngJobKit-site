Return the sum of the integers `a` and `b` without using the `+` or `-` operators. That rules out
`+=`, `-=`, `++`, `--` and unary minus too, and library calls that add for you, such as Python's
`sum` or `operator.add`. The bitwise operators (`&`, `|`, `^`, `~`, `<<`, `>>`) and comparisons
are all allowed.

Treat `a` and `b` as 32-bit signed integers, as Java and C++ store them. Every sum in the tests
fits in that range.

The tests can only check the answer: in no language can they see which operators your code uses.
Keeping to the rule is up to you, as it would be in an interview where someone reads your code.

**Example 1**

```
Input:  a = 11, b = 7
Output: 18
```

Added in binary, column by column, the carries ripple all the way from bit 0 to bit 4:

```grid
collabels: 4 3 2 1 0
rowlabels: carry "a = 11" "b = 7" "sum = 18"
1 1 1 1 _
0 1 0 1 1
0 0 1 1 1
1 0 0 1 0
highlight: 3,0 3,3
caption: 01011 + 00111 = 10010: every column but the last receives a carry
```

**Example 2**

```
Input:  a = -12, b = 4
Output: -8
```

Negative numbers work too. The result can be negative.

**Example 3**

```
Input:  a = 25, b = -25
Output: 0
```

A number plus its negation is 0.

**Constraints**

- `-10^9 <= a, b <= 10^9`
- Don't use `+` or `-` (the tests can't check this).
