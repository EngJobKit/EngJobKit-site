## Understand the problem

We want the number of zeros at the end of `n!`, which is the number of times 10 divides it. The
first few:

| n | n! | trailing zeros |
|---|---|---|
| 4 | 24 | 0 |
| 5 | 120 | 1 |
| 9 | 362,880 | 1 |
| 10 | 3,628,800 | 2 |
| 12 | 479,001,600 | 2 |
| 24 | 620,448,401,733,239,439,360,000 | 4 |
| 25 | 15,511,210,043,330,985,984,000,000 | 6 |

Edge cases worth saying out loud:

- **`n = 0`**: 0! is 1, so the answer is 0. Every `n` below 5 gives 0.
- **The count can jump by more than one**: from 24 to 25 it goes from 4 to 6. Anything that adds
  one zero per multiple of 5 is wrong from 25 on.
- **Zeros inside the number don't count**: 12! = 479,001,600 has four zeros, but only two at the
  end.

## Brute force: compute n! and count

Python's integers never overflow, so we can multiply the factorial out and strip zeros from it:

```python
def trailing_zeroes(n: int) -> int:
    f = 1
    for i in range(2, n + 1):
        f *= i
    zeros = 0
    while f % 10 == 0:
        f //= 10
        zeros += 1
    return zeros
```

It's correct, and in Python it is fast enough for these constraints: 10^4! has 35,660 digits, and
building it and dividing it down takes a few tens of milliseconds. That's why the tests here have
no time limit: they check correctness only. It still isn't what an interviewer wants, for two
reasons:

- **The cost grows fast.** Each multiplication works on a number with thousands of digits, so the
  work grows faster than n² (see
  [common complexities](#/algo/learn/complexity/common-complexities)). At `n = 10^6` the factorial
  has 5.5 million digits.
- **Other languages can't hold it.** A 64-bit `long` overflows at 21!, so in Java or C++ this needs
  a big-integer library. The overflowed product is garbage, and the tests from `n = 25` up catch
  it.

A trap on the way: `len(s) - len(s.rstrip("0"))` with `s = str(f)` looks neater, but Python 3.11+
refuses to turn an integer of more than 4,300 digits into a string, so it raises `ValueError` from
about `n = 1,560`.

## The key insight: count the factors of 5

A trailing zero is a factor of 10 = 2 × 5. Write each number from 1 to 10 as a product of primes
and count its 2s and 5s:

```grid
collabels: 1 2 3 4 5 6 7 8 9 10
rowlabels: 2s 5s
0 1 0 2 0 1 0 3 0 1
0 0 0 0 1 0 0 0 0 1
highlight: 1,4 1,9
caption: 10! has eight 2s but only two 5s: two pairs, so 3,628,800 ends in two zeros
```

Each zero needs one 2 and one 5. Every even number brings at least one 2, but only every fifth
number brings a 5, so the 2s never run out first. **The answer is the number of 5s in the prime
factorization of `n!`.**

Counting them is the next question. Each multiple of 5 up to `n` brings one 5, and there are
`n // 5` of those. But some bring more than one:

```grid
collabels: 5 10 15 20 25
rowlabels: "as 5s" "5s"
5 2·5 3·5 4·5 5·5
1 1 1 1 2
highlight: 0,4 1,4
caption: up to 26, 25 = 5 · 5 brings a second 5: 26! has six 5s, so six zeros
```

So count in layers: every multiple of 5 brings its first 5, every multiple of 25 a second, every
multiple of 125 a third:

> zeros(n) = n // 5 + n // 25 + n // 125 + n // 625 + ...

The terms reach 0 once the power of 5 passes `n`, so the sum is short: five terms for `n = 10^4`.
(This is Legendre's formula for the power of a prime in `n!`.)

To compute it, divide `n` by 5 and add, then divide the result by 5 and add again. Dividing twice
by 5 is the same as dividing once by 25 (`(n // 5) // 5 == n // 25`), so each step yields the next
term:

```grid
collabels: start "1" "2" "3"
rowlabels: n zeros
130 26 5 1
0 26 31 32
highlight: 1,3
caption: n = 130: 26 multiples of 5, 5 of 25, 1 of 125, so 130! ends in 32 zeros
```

Going from "compute the whole thing" to "count only what produces the answer" is the usual
[optimize](#/algo/learn/approach/optimize) step: the zeros depend on the 5s alone, and the 5s can
be counted without multiplying anything.

## The solution

```solution
```

**Why it works.** After the k-th division, `n` holds the original `n // 5^k`: the number of values
up to `n` that are multiples of `5^k`. A number that holds exactly `j` factors of 5 is a multiple
of 5, 25, ..., `5^j`, so it is counted once in each of the first `j` terms: `j` times in all,
which is its contribution of 5s.

**Divide `n`, don't multiply a power.** The other common way to write it,
`p = 5; while p <= n: zeros += n // p; p *= 5`, gives the same answer, but in Java or C++ `p`
overflows an `int` once it passes 2^31 (5^14 is about 6 × 10^9), which happens when `n` is near
the top of the `int` range. Dividing `n` can't overflow.

## Complexity

- **Time: O(log n).** Each step divides `n` by 5, so there are about log₅ n steps: 5 for
  `n = 10^4`, 13 for `n = 10^9`.
- **Space: O(1).**

## Pitfalls and variations

- **Only `n // 5`.** Misses the extra 5s of 25, 50, 75...: it gives 5 for `n = 25` instead of 6.
- **Counting multiples of 10.** 5! = 120 already has a zero, from 2 × 5, with no 10 in sight.
- **Counting 2s, or `min(2s, 5s)` the slow way.** The 2s always outnumber the 5s, so only the 5s
  matter, and counting factors number by number is O(n log n) where the formula is O(log n).
- **Trailing zeros in another base.** In base 12 = 2² × 3, a trailing zero needs two 2s and one
  3. Count each prime's power in `n!` with the same layered sum (dividing by 2, then by 3), divide
  the count of 2s by 2, and take the smaller of the two.
- **The reverse question: how many `n` give exactly `k` zeros?** The count never goes down as `n`
  grows and only jumps at multiples of 5, so the answer is always 0 or 5. Find the smallest `n`
  with at least `k` zeros by
  [binary search on the answer](#/algo/learn/patterns/binary-search-on-the-answer), using this
  function as the check.
- **How many digits does `n!` have?** Sum `log10(i)` for `i` from 1 to `n`, round down and add 1,
  again without computing the product.

The same "work on the binary or decimal digits without building the big number" spirit runs
through [Reverse Integer](#/algo/problem/a285_reverse_integer).
