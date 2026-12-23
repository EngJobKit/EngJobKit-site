**Hint 1.** A number ends in a zero for every factor of 10 it contains, and 10 = 2 × 5. So the
question is how many 2s and 5s the product 1 × 2 × ... × `n` collects, and how many pairs they make.

**Hint 2.** Every second number brings a 2, but only every fifth brings a 5. The 5s run out first,
so the answer is the number of 5s in `n!`.

**Hint 3.** `n // 5` numbers up to `n` are multiples of 5. That's not the whole count: 25 = 5 × 5
brings two 5s, and 125 brings three. How many numbers up to `n` bring a second 5? A third?

**Hint 4.** The answer is `n // 5 + n // 25 + n // 125 + ...`, stopping when the power of 5 passes
`n`. A loop that divides `n` by 5 and adds the result, until `n` is 0, adds exactly these terms.
