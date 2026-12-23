**Hint 1.** Any string that divides `str1` is a prefix of `str1`, and its length divides
`len(str1)`. So the candidates are prefixes whose length divides both lengths. Checking each one
is a fine brute force.

**Hint 2.** Suppose some `x` divides both, so `str1` is `x` repeated `a` times and `str2` is `x`
repeated `b` times. What do `str1 + str2` and `str2 + str1` look like then?

**Hint 3.** Both are `x` repeated `a + b` times, so they are equal. If `str1 + str2 !=
str2 + str1`, no common divisor exists and the answer is `""`.

**Hint 4.** When the two concatenations are equal, a common divisor exists, and the longest one
is the prefix whose length is the greatest common divisor of the two lengths: `str1[:gcd(len(str1),
len(str2))]`. Euclid's algorithm on the strings themselves (cut the shorter string off the front of
the longer one, and repeat) shows why.
