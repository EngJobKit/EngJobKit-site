An arithmetic expression is written in **reverse Polish notation** when every operator comes
straight after its two operands instead of between them: `3 4 +` means 3 + 4, and `5 1 2 + *`
means 5 × (1 + 2). No parentheses are ever needed, because the order of the tokens already says
what to compute first.

You are given the expression as a list of tokens. Each token is either an integer, which may be
negative (`"-6"`), or one of the four operators `"+"`, `"-"`, `"*"` and `"/"`. Evaluate it and
return the result.

- An operator works on the two values just before it: in `a b -` the result is a − b, and in
  `a b /` it is a ÷ b.
- Division between integers **truncates toward zero**: 7 ÷ 2 is 3, and −7 ÷ 2 is −3 (not −4).
- The expression is always valid, never divides by zero, and the result and every value
  computed along the way fit in a 32-bit signed integer.

**Example 1**

```
Input:  tokens = ["7", "2", "3", "*", "-"]
Output: 1
```

The `*` applies to the two values just before it, 2 and 3, giving 6. The `-` then works on 7 and
that 6: 7 − 6 = 1.

**Example 2**

```
Input:  tokens = ["6", "2", "+", "5", "3", "-", "*", "4", "/"]
Output: 4
```

This is (6 + 2) × (5 − 3) ÷ 4 = 8 × 2 ÷ 4 = 4.

```array
label: tokens
values: 6 2 + 5 3 - * 4 /
highlight: 2 5 6 8
caption: each operator (highlighted) takes the two values computed just before it
```

**Example 3**

```
Input:  tokens = ["-17", "5", "/"]
Output: -3
```

−17 ÷ 5 is −3.4, and truncating toward zero gives −3. Rounding down would give −4, which is
wrong here.

**Constraints**

- `1 <= len(tokens) <= 2 * 10^4`
- Each token is `"+"`, `"-"`, `"*"`, `"/"` or an integer from -200 to 200.
- The tokens form a valid expression with no division by zero.
- The result and every intermediate value fit in a 32-bit signed integer.
