## Understand the problem

We want the largest whole number whose square fits under `x`. For `x = 20`:

```grid
rowlabels: r "r * r" "<= 20?"
0 1 2 3 4 5 6
0 1 4 9 16 25 36
yes yes yes yes yes no no
highlight: 0,4 1,4 2,4
caption: x = 20: the last r whose square fits is 4
```

Cases to say out loud:

- **`x = 0` and `x = 1`**: the answer is `x` itself. Both trip up searches that start at 1 or
  stop at `x // 2`.
- **Perfect squares**: `x = 25` → 5, exactly (Example 1).
- **One below a perfect square**: `x = 99` → 9, not 10 (Example 3).
- **The largest input**, `2^31 - 1` → 46340. Squaring a candidate near there overflows a 32-bit
  int.

## Brute force: count up

```python
r = 0
while (r + 1) * (r + 1) <= x:
    r += 1
return r
```

**O(√x) time**: about 46,000 steps for the largest `x`, O(1) space. That's quick in absolute
terms, and the tests can't time the difference (a single call finishes in a few milliseconds).
The constraints still point past it: with inputs up to 2^31, the
[input size](#/algo/learn/complexity/input-size-tells-you-the-target) says the expected answer is
logarithmic. And the tests can't see whether you called `math.isqrt`; the interviewer can, and the
problem forbids it because the question is how you'd compute it.

## The key insight: binary search on the answer, for the last yes

"Is `r * r <= x`?" is monotonic: yes up to the answer, no after it. So the answer can be found by
[binary search on the answer](#/algo/learn/patterns/binary-search-on-the-answer), the same idea
as [Koko Eating Bananas](#/algo/problem/a45_koko_eating_bananas), which explains it in full. The
range is `0..x`, since `x * x >= x` for every `x >= 0`.

One difference from Koko: there we wanted the **first** yes (the slowest speed that works). Here
we want the **last** yes (the largest root that fits). That flips the updates:

| | first yes (Koko) | last yes (here) |
|---|---|---|
| `mid` is a yes | `hi = mid` | `lo = mid` |
| `mid` is a no | `lo = mid + 1` | `hi = mid - 1` |
| `mid` rounds | down: `(lo + hi) // 2` | **up**: `(lo + hi + 1) // 2` |

The rounding matters. With `lo = mid`, the range only shrinks if `mid > lo`. When `hi = lo + 1`,
rounding down gives `mid = lo`, and if that's a yes, `lo = mid` changes nothing, forever.
Rounding up gives `mid = hi` instead, and either branch shrinks the range.

The search for `x = 20`, over the candidates 0 to 20:

```array
label: r
values: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
indices: false
pointers: lo=0 mid=10 hi=20
caption: 10 * 10 = 100 > 20, a no: hi = 9
---
label: r
values: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
indices: false
pointers: lo=0 mid=5 hi=9
dim: 10..20
caption: 25 > 20, a no: hi = 4
---
label: r
values: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
indices: false
pointers: lo=0 mid=2 hi=4
dim: 5..20
caption: 4 <= 20, a yes: lo = 2
---
label: r
values: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
indices: false
pointers: lo=2 mid=3 hi=4
dim: 0..1 5..20
caption: 9 <= 20, a yes: lo = 3
---
label: r
values: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
indices: false
pointers: lo=3 mid=4 hi=4
dim: 0..2 5..20
caption: mid rounds up to 4. 16 <= 20, a yes: lo = 4 = hi, the answer
```

## The solution

```solution
```

**Why it's correct.** The answer is always in `[lo, hi]`: it starts in `[0, x]`, a yes keeps
`mid` (it might be the last yes), and a no discards only `mid` and above, which are all no.
Because `mid` rounds up, `lo < mid <= hi` while `lo < hi`, so both branches shrink the range,
and the loop ends at `lo == hi`, the last yes.

## Complexity

- **Time: O(log x).** About 31 steps for `x` near 2^31, against 46,000 for counting up.
- **Space: O(1).**

## Pitfalls and variations

- **Overflow, twice.** In Java or C++, `mid * mid` on ints overflows once `mid` passes 46,340,
  and a negative product looks like a yes. Compare `mid <= x / mid` instead (`mid` is at least 1
  there), or square in 64 bits. And with `x = 2^31 - 1`, the round-up midpoint
  `lo + (hi - lo + 1) / 2` overflows too, at the very first step: `hi - lo + 1` is 2^31. The
  simplest fix for both is to keep `lo`, `hi` and `mid` in 64-bit `long`s, as the Java and C++
  versions do.
- **Rounding `mid` down with `lo = mid`.** The infinite loop above. If you'd rather keep the
  first-yes template, search for the first `r` with `r * r > x` over `0..x + 1` and return it
  minus one.
- **Starting at `lo = 1` or `hi = x // 2`.** Both are fine optimizations for larger `x`, and both
  break `x = 0` or `x = 1` unless you handle them first.
  [Test](#/algo/learn/approach/test-it) 0, 1, 2, 4 and the largest input.
- **Floating point.** `int(x ** 0.5)` happens to be right for every `x` below 2^31, but a double
  has 53 bits of precision, and for larger integers the rounding can land one off. Integer
  arithmetic is exact at any size.
- **Follow-up: Newton's method.** Start at `r = x` and repeat `r = (r + x // r) // 2` while
  `r * r > x`. Each step roughly doubles the number of correct digits, so it converges in a
  handful of iterations. Worth mentioning as the faster answer; binary search is the one that's
  easy to get right on a whiteboard.
- **Follow-up: decimals.** For the root to within `1e-6`, binary-search over floats, halving
  `[lo, hi]` a fixed number of times (about 50) instead of until `lo == hi`.
- **Follow-up: is `x` a perfect square?** (Valid Perfect Square.) The same search, then check
  `r * r == x`. A cube root or k-th root changes only the test.
