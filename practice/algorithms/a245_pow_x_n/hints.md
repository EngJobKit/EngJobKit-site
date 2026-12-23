**Hint 1.** Multiplying `x` by itself `|n|` times is correct, but `n` can be about two billion.
How can you get `x^8` with far fewer than seven multiplications?

**Hint 2.** `x^8 = (x^4)^2`, `x^4 = (x^2)^2` and `x^2 = x · x`: three squarings. In general
`x^n = (x^(n/2))^2` when `n` is even, and `x · (x^((n-1)/2))^2` when it is odd. Each step halves
`n`, so there are about log₂ n steps. Compute the half power once, not twice.

**Hint 3.** Deal with the sign first: `x^n = (1/x)^(-n)` for negative `n`. In Java and C++,
`-n` overflows a 32-bit int when `n = -2^31`, so copy `n` into a 64-bit integer before negating it.

**Hint 4.** Without recursion, read the bits of `n` from the lowest: `x^13 = x^8 · x^4 · x^1`
because 13 is `1101` in binary. Keep `power = x` and square it at every bit, and multiply it into
the result whenever the current bit is 1.
