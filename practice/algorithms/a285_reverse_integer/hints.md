**Hint 1.** You don't need a string. `x % 10` is the last digit of a non-negative `x` and `x // 10`
drops it, while `rev * 10 + digit` appends a digit to `rev`. Moving digits one at a time from `x`
to `rev` reverses them.

**Hint 2.** Only the push, `rev * 10 + digit`, can overflow. In a language with 32-bit integers
that value would already have wrapped around before you could compare it with the limit, so the
check must come before the push.

**Hint 3.** `rev * 10 + digit > 2,147,483,647` exactly when `rev > 214,748,364`, or `rev` equals
214,748,364 and `digit > 7`. Both sides of that test fit in 32 bits. The negative side is the same,
with 214,748,364 and 8.

**Hint 4.** Negative numbers: in Python, work on `abs(x)` and put the sign back at the end, because
`-563 % 10` is 7 there. In Java and C++, `%` keeps the sign (`-563 % 10` is -3), so the same loop
works on negative numbers directly, without `abs`, which can't handle -2^31.
