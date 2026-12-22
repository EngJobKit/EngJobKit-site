**Hint 1.** Start with one number. `x & 1` is its last bit, and `x >> 1` drops that bit. Repeating
the two until nothing is left counts the 1s.

**Hint 2.** Doing that for every number repeats a lot of work. Write 6 and 13 in binary: 110 and
1101. When you get to 13, what do you already know?

**Hint 3.** `i >> 1` is `i` without its last bit, and it's a smaller number, so its count is already
in the list. How does the last bit change the count?

**Hint 4.** `counts[i] = counts[i >> 1] + (i & 1)`, for `i` from 1 to `n`, starting from
`counts[0] = 0`. This is [dynamic programming](#/algo/learn/dynamic-programming/one-dimensional-dp)
with one line of work per number.
