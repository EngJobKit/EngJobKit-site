`s` is an arithmetic expression made of non-negative integers, the operators `+`, `-`, `*` and
`/`, and spaces. There are no parentheses. Evaluate it and return the result.

- `*` and `/` are applied before `+` and `-`. Operators of the same kind are applied from left to
  right.
- `/` is integer division that drops the fractional part: `7 / 2` is 3.
- Spaces can appear anywhere between numbers and operators, and mean nothing.

`s` is always valid: it starts and ends with a number, numbers and operators alternate (there is
no unary minus), and nothing is divided by zero. Don't use a built-in that runs a string as code,
such as Python's `eval`.

**Example 1**

```
Input:  s = "2 + 3 * 4"
Output: 14
```

The multiplication goes first: 3 * 4 = 12, then 2 + 12 = 14.

**Example 2**

```
Input:  s = " 20 / 3 - 1 "
Output: 5
```

20 / 3 is 6 once the fraction is dropped, and 6 - 1 = 5.

**Example 3**

```
Input:  s = "8 - 9 / 2 * 3"
Output: -4
```

`/` and `*` go left to right: 9 / 2 = 4, then 4 * 3 = 12, and 8 - 12 = -4. Doing `2 * 3` first
would give 8 - 1 = 7, which is wrong.

**Constraints**

- `1 <= len(s) <= 10^5`
- `s` contains only digits, `+`, `-`, `*`, `/` and spaces.
- Every number is between 0 and 2^31 - 1.
- The result, and every value worked out along the way, fit in a signed 32-bit integer.
