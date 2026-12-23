**Hint 1.** Do it the way you would on paper: multiply single digits, and carry. A single digit is
`ord(c) - ord("0")`. How many digits can the product of an m-digit and an n-digit number have?

**Hint 2.** At most `m + n`, so the answer fits in an array of `m + n` digit slots. The paper method
builds a row per digit of `num2` and adds the rows, but you can skip the rows: where does each
product of one digit of `num1` and one digit of `num2` land?

**Hint 3.** Digit `i` of `num1` (from the left) is worth `10^(m-1-i)` and digit `j` of `num2` is
worth `10^(n-1-j)`. Their product lands in slot `i + j + 1`, counting slots from the left. Add
every digit product into its slot.

**Hint 4.** Then walk the slots from right to left, keeping `total % 10` in each and carrying
`total // 10` into the next. Finally skip leading zeros, but keep one digit if the product is 0.
