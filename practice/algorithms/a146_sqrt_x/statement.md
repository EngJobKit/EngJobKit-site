Given a non-negative integer `x`, return its square root rounded down to a whole number: the
largest integer `r` with `r * r <= x`.

Don't use a built-in square root or power: no `math.sqrt`, `math.isqrt`, `x ** 0.5` or `pow`
(or their equivalents in other languages).

**Example 1**

```
Input:  x = 25
Output: 5
```

25 is a perfect square: 5 × 5 = 25.

**Example 2**

```
Input:  x = 20
Output: 4
```

The square root of 20 is about 4.47. Rounded down, that's 4: 4 × 4 = 16 fits under 20, and
5 × 5 = 25 doesn't.

**Example 3**

```
Input:  x = 99
Output: 9
```

Just below a perfect square: 9 × 9 = 81 <= 99, but 10 × 10 = 100 is one too many.

**Constraints**

- `0 <= x <= 2^31 - 1`
