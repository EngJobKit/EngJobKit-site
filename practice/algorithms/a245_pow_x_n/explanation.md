## Understand the problem

We need `x^n` for a float `x` and any 32-bit `n`. Three cases by the sign of `n`:

- `n > 0`: `x` multiplied by itself `n` times. For example, 3^13 = 1,594,323.
- `n = 0`: 1, for any non-zero `x` (the constraints rule out 0^0).
- `n < 0`: the reciprocal, `x^n = 1 / x^(-n) = (1/x)^(-n)`. So 4^-2 = 1/16.

Edge cases to say out loud:

- **A negative `x`**: the sign of the answer depends on whether `n` is odd. (-3)^3 = -27 but
  (-2)^10 = 1,024.
- **`n = -2^31`**: its negation, 2^31, doesn't fit in a 32-bit int. Java and C++ code that does
  `n = -n` on an int is wrong for exactly this input.
- **Results too small for a double**, such as 2^-2147483648, round to 0.0. That is the expected
  answer.
- **Rounding.** The answer is a float, and different correct methods round slightly differently,
  so the tests accept a relative error of 10^-5.

## Brute force

Multiply `|n|` times:

```python
def my_pow(x: float, n: int) -> float:
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    for _ in range(n):
        result *= x
    return result
```

That is **O(|n|)** multiplications. With `n` near 2^31, about two billion of them: minutes in
Python and seconds even in compiled code. The time-limited tests use those exponents.

## The key insight: halve the exponent

You don't need seven multiplications to get `x^8`: square `x` to get `x^2`, square that to get
`x^4`, and square once more. In general:

- if `n` is even, `x^n = (x^(n/2))^2`
- if `n` is odd, `x^n = x · (x^((n-1)/2))^2`

Each step halves `n`, so after about log₂ n steps it reaches 0. That is a
[divide and conquer](#/algo/learn/complexity/divide-and-conquer) recursion with one subproblem of
half the size:

```python
def my_pow(x: float, n: int) -> float:
    if n < 0:
        return my_pow(1 / x, -n)
    if n == 0:
        return 1.0
    half = my_pow(x, n // 2)  # computed once, used twice
    return half * half if n % 2 == 0 else half * half * x
```

The calls for 3^13. Each level costs one or two multiplications, and there are 5 levels instead of
12 multiplications in a row:

```mermaid
flowchart TD
  a["3^13 = 3 × (3^6)²"] --> b["3^6 = (3^3)²"]
  b --> c["3^3 = 3 × (3^1)²"]
  c --> d["3^1 = 3 × (3^0)²"]
  d --> e["3^0 = 1"]:::good
```

**The same thing without recursion: read the bits of `n`.** 13 is `1101` in binary, so
13 = 8 + 4 + 1 and 3^13 = 3^8 · 3^4 · 3^1. The powers 3^1, 3^2, 3^4, 3^8 come from squaring over
and over, and the result multiplies in the ones whose
[bit](#/algo/learn/data-structures/bit-manipulation) is set. Each row below is the state after
handling one bit, lowest first:

```grid
collabels: n power result
rowlabels: start "bit 0" "bit 1" "bit 2" "bit 3"
1101 3 1
110 9 3
11 81 3
1 6561 243
0 43046721 1594323
highlight: 1,2 3,2 4,2
caption: x = 3, n = 13: the result takes 3, 81 and 6561, skipping 9
```

At bit 1 the bit is 0, so the result skips 9 = 3^2, and the power is squared anyway. Four bits,
seven multiplications, and for `n` = 2^31 - 1 at most 62.

## The solution

```solution
```

**Why it works.** After the sign is handled, the loop keeps `result × power^n` equal to the answer
(`n` being the bits not yet read). It starts true: `1 × x^n`. If the lowest bit is 1, moving one
`power` into `result` uses up that bit. Then squaring `power` while shifting `n` right by one keeps
`power^n` the same, since `(p²)^(n/2) = p^n` for even `n`. When `n` reaches 0, `result` is the
answer.

What to watch for:

- **Handle the sign first.** Python's `n >> 1` and `n // 2` round towards minus infinity, so a
  negative `n` never reaches 0: -1 >> 1 is -1 again.
- **Invert `x`, not the result.** `1 / x^|n|` builds `x^|n|` first, which can overflow to infinity
  even when the answer is tiny. Inverting `x` first keeps the powers shrinking.
- **The built-in.** `x ** n`, `pow` and `Math.pow` do all this for you, and the tests can't stop
  you from calling them. In an interview they are off limits: the question is the algorithm.

## Complexity

- **Time: O(log |n|).** One loop pass per bit of `n`, at most 32, with at most two multiplications
  each.
- **Space: O(1).** The recursive version uses O(log |n|) stack, which is only about 32 calls.

**Precision.** Every multiplication rounds, and squaring doubles the relative error of what it
squares. For `n` near 2^31 the error can grow to about 2^31 × 10^-16 ≈ 2 × 10^-7, which is why the
tests allow 10^-5. They check the error **relative** to the answer, so 0 is not accepted for
1.0000000000000011e-10.

## Pitfalls and variations

- **Computing the half twice.** `my_pow(x, n // 2) * my_pow(x, n // 2)` makes two calls of half
  the size at every level: T(n) = 2T(n/2) + O(1), which is O(n) again. The
  [recursion tree](#/algo/learn/complexity/recursion-trees) doubles at every level.
- **Negating -2^31.** In Java, `-n` of the int -2^31 is -2^31 again, so a `while (n > 0)` loop
  never runs and returns 1.0. In C++ it is undefined behaviour. Copy `n` into a `long` or
  `long long` before negating it. This app's Java and C++ starters declare `int n`, and the tests
  include -2^31, so this trap is tested.
- **`while (n != 0)` with a negative `n`** in Java or C++: `>>` keeps the sign bit, so -1 >> 1 is
  -1 and the loop never ends.
- **Follow-up: modular power.** `a^b mod m` for huge `b` (as in RSA) is the same loop with
  `% m` after every multiplication, which keeps the numbers small. Python's `pow(a, b, m)` does
  exactly that.
- **Follow-up: matrix power.** The same squaring works for anything you can multiply. Raising the
  2 × 2 matrix `[[1, 1], [1, 0]]` to the n-th power gives the n-th Fibonacci number in
  O(log n) steps.
