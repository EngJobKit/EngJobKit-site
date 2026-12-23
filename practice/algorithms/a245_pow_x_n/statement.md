Compute `x` raised to the power `n`, where `x` is a float and `n` is a whole number that may be
negative or zero. A negative power means the reciprocal: `x^-n = 1 / x^n`.

Build it from multiplications yourself, without the language's power operator or function (`**`,
`pow`, `math.pow`, `Math.pow`). The tests can't check this, but an interviewer will.

The answer is accepted if it is within a relative error of `10^-5` of the true value.

**Example 1**

```
Input:  x = 2.5, n = 3
Output: 15.625
```

2.5 × 2.5 × 2.5 = 15.625.

**Example 2**

```
Input:  x = 4.0, n = -2
Output: 0.0625
```

4² = 16, and a negative power takes the reciprocal: 1 / 16 = 0.0625.

**Example 3**

```
Input:  x = -3.0, n = 3
Output: -27.0
```

An odd power of a negative number stays negative.

**Constraints**

- `-100.0 < x < 100.0`
- `-2^31 <= n <= 2^31 - 1`
- `x` is not 0 when `n <= 0`.
- The true value of `x^n` is between `-10^10` and `10^10`. A value too small for a float to hold
  (such as `2^-2147483648`) is expected as `0.0`.
