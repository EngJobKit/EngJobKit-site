`s` is an arithmetic expression made of non-negative integers, `+`, `-`, parentheses and spaces.
Evaluate it and return the result.

- `+` and `-` are applied from left to right, and parentheses group as usual.
- `-` can also negate what follows it, at the start of `s` or right after `(`: `-4` and
  `-(2 + 3)` are allowed. `+` is never used that way.
- Spaces can appear anywhere between numbers, operators and parentheses, and mean nothing.

`s` is always a valid expression: the parentheses balance and two operators never stand side by
side. Don't use a built-in that runs a string as code, such as Python's `eval`.

**Example 1**

```
Input:  s = "7 - 3 + 2"
Output: 6
```

From left to right: 7 - 3 = 4, then 4 + 2 = 6. The minus applies to the 3 only, not to `3 + 2`.

**Example 2**

```
Input:  s = "10 - (4 - (2 + 1))"
Output: 9
```

The innermost group is 3, so the middle one is 4 - 3 = 1, and the whole expression is 10 - 1 = 9.

**Example 3**

```
Input:  s = "-(3 - 5) + 12"
Output: 14
```

The group is -2, the leading minus turns it into 2, and 2 + 12 = 14.

**Constraints**

- `1 <= len(s) <= 10^5`
- `s` contains only digits, `+`, `-`, `(`, `)` and spaces.
- Parentheses nest at most 1,000 deep.
- Every number in `s`, the result, and every value worked out along the way fit in a signed 32-bit
  integer.
