## Understand the problem

Reverse the decimal digits of `x` and keep the sign. Three things make it more than a one-liner:

- **Zeros.** Trailing zeros of `x` become leading zeros and disappear: 1200 → 21, -560 → -65.
  Zero itself stays 0.
- **Overflow.** Every input fits in 32 bits, but its reversal may not: 1,999,999,999 reverses to
  9,999,999,991. Only 10-digit inputs can overflow, because a reversed 9-digit number is at most
  999,999,999.
- **The 32-bit rule.** We may never hold a value outside the range, even for a moment.

The range isn't symmetric. 32 bits in two's complement hold 2^32 values, and one of them is 0, so
there is one more negative number than positive ones:

| | value |
|---|---|
| largest, `INT_MAX` | 2^31 - 1 = 2,147,483,647 |
| smallest, `INT_MIN` | -2^31 = -2,147,483,648 |

The rule is why "reverse, then compare with `INT_MAX`" doesn't work in a 32-bit language. When a
result overflows, the processor keeps only its low 32 bits: 9,999,999,991 becomes 1,410,065,399,
which is in range and looks like a valid answer. By the time you compare, the evidence is gone.
That's worth saying while you [clarify the problem](#/algo/learn/approach/clarify-and-work-examples),
together with "what do we return on overflow?".

## Brute force: go through a string

```python
def reverse(x: int) -> int:
    r = int(str(abs(x))[::-1])  # "8103" from "3018"; int() drops leading zeros
    r = -r if x < 0 else r
    return r if -(2**31) <= r <= 2**31 - 1 else 0
```

It's correct in Python and takes O(d) time for d digits, so the tests accept it: they can check
only answers, not which values a solution held. But `r` is compared with the bounds after it was
built, which breaks the 32-bit rule. The Java equivalent, reversing into a `long` and checking at
the end, breaks it the same way. Mention the shortcut, then do it with arithmetic and a check
before each step: that's the point of the question.

## The key insight: check before you push

Move the digits one at a time. **Pop** the last digit off `x` with `x % 10` and `x // 10`, and
**push** it onto `rev` with `rev * 10 + digit`. For 3018:

```grid
collabels: start 1 2 3 4
rowlabels: x digit rev
3018 301 30 3 0
_ 8 1 0 3
0 8 81 810 8103
highlight: 2,4
caption: each step moves the last digit of x to the end of rev
```

The pop only makes `x` smaller, so the push is the only step that can overflow. It overflows when
`rev * 10 + digit > INT_MAX`. Rearranged so that nothing overflows while testing:

> overflow exactly when `rev > INT_MAX // 10`, or `rev == INT_MAX // 10` and `digit > INT_MAX % 10`

with `INT_MAX // 10 = 214,748,364` and `INT_MAX % 10 = 7`. Compare `rev` with the first nine digits
of `INT_MAX`: if `rev` is already bigger, any tenth digit overflows. Here is 1,563,847,412, just
before its last push:

```grid
collabels: 1 2 3 4 5 6 7 8 9 10
rowlabels: INT_MAX rev
2 1 4 7 4 8 3 6 4 7
2 1 4 7 4 8 3 6 5 _
highlight: 0,8 1,8
caption: rev = 214,748,365 > 214,748,364: pushing any digit overflows, return 0
```

With 1,463,847,412 instead, `rev` is 214,748,364 at that point: equal, and the last digit is 1,
not above 7, so the push is safe and the answer is 2,147,483,641.

## The solution

```solution
```

**Negative numbers.** Python's `%` and `//` round toward minus infinity, so `-563 % 10` is 7 and
`-563 // 10` is -57: popping digits off a negative number gives the wrong ones. The Python version
therefore reverses `abs(x)` and puts the sign back. One bound covers both signs: a negative result
may go down to -2,147,483,648, but reaching exactly that would take the input -8,463,847,412, which
isn't a 32-bit number.

Java and C++ round toward zero, so there `-563 % 10` is -3 and `-563 / 10` is -56. Their versions
pop negative digits straight off a negative `x`, and `rev` stays negative, with a second check
against `INT_MIN / 10 = -214,748,364` and the digit -8. That avoids `abs`, which can't make
-2^31 positive: `Math.abs(Integer.MIN_VALUE)` is still negative in Java, and `abs(INT_MIN)` is
undefined behaviour in C++.

**The `digit > 7` half.** For a 10-digit input, the last digit pushed is its first digit, 1 or
2, so in this problem only the `rev > 214,748,364` half ever fires. Keep both halves anyway: the
same check is how you guard any `n * 10 + d`, for example when parsing a number from a string.

## Complexity

- **Time: O(d)**, where d is the number of digits, at most 10. That's O(log |x|).
- **Space: O(1).**

## Pitfalls and variations

- **Checking after the push.** `if rev * 10 + digit > INT_MAX` computes the overflowed value first.
  Python hides the bug; Java and C++ don't.
- **Popping digits off a negative number in Python.** `%` and `//` floor, so take `abs(x)` first.
- **`abs` of -2^31** in Java or C++, as above.
- **Forgetting the zero cases.** `x = 0` must return 0 (the loop doesn't run), and trailing zeros
  vanish on their own because `0 * 10 + 0` is still 0. [Test](#/algo/learn/approach/test-it)
  0, a number ending in zeros, a negative number, and the two 10-digit edges: one whose reversal
  just fits and one whose reversal just overflows.
- **Palindrome Number.** Is `x` the same reversed? Reverse only the lower half of its digits
  (stop when `rev >= x`) and compare, which can't overflow at all.
- **String to Integer.** Parsing digits from a string with `n = n * 10 + d` needs exactly this
  overflow check, clamping instead of returning 0.
- **Reversing bits instead of digits.** Pop with `n & 1`, push with `(rev << 1) | bit`, for a
  fixed 32 steps: [Reverse Bits](#/algo/problem/a288_reverse_bits).
