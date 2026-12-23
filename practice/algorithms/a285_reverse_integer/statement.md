Given a 32-bit signed integer `x`, return the number whose decimal digits are the digits of `x` in
reverse order, with the same sign. Zeros that end up in front disappear: 1200 reversed is 21.

If the reversed number is outside the 32-bit signed range, from -2^31 = -2,147,483,648 to
2^31 - 1 = 2,147,483,647, return 0 instead.

Assume that only 32-bit signed integers exist: your solution should never hold a value outside
that range, not even halfway through a calculation. Python's integers never overflow, so in
Python, check that a step would stay in range before you take it.

**Example 1**

```
Input:  x = 3018
Output: 8103
```

```array
label: x
values: 3 0 1 8
---
label: reversed
values: 8 1 0 3
```

**Example 2**

```
Input:  x = -560
Output: -65
```

The sign stays in front, and the 0 that would lead, as in -065, disappears.

**Example 3**

```
Input:  x = 1999999999
Output: 0
```

Reversed, it would be 9,999,999,991, far above 2,147,483,647.

**Constraints**

- `-2^31 <= x <= 2^31 - 1`
