## Understand the problem

The numbers can have 200 digits each. A 64-bit integer holds only 19, so in Java or C++ there is no
built-in number to convert them to, short of a big-integer library. Python's `int` has no limit,
which is exactly why the statement forbids converting the whole strings: the question is whether
you can do long multiplication by hand, in code. The tests can't enforce the rule, since
`str(int(num1) * int(num2))` gives the right answer, but an interviewer will reject it.

How long is the answer? An m-digit number is below `10^m` and an n-digit number below `10^n`, so
the product is below `10^(m + n)`: **at most `m + n` digits**. If neither is 0, it has at least
`m + n - 1`. For Example 3, 456 × 78 = 35,568 has 3 + 2 = 5 digits, while 99 × 9 = 891 has only 3.

Edge cases:

- **A zero factor.** The answer is `"0"`, not `"000"` and not `""`.
- **Carries that ripple**: 999 × 999 = 998,001 carries in every column.
- **Trailing zeros** in the inputs are ordinary digits: 100 × 1,000 = 100,000.

## Brute force: the paper method

On paper you multiply `num1` by each digit of `num2`, shift each row one more place to the left,
and add the rows:

```
       456
   ×    78
   -------
      3648    456 × 8
     3192     456 × 7, shifted one place
   -------
     35568
```

In code that needs two helpers, "multiply a digit string by one digit" and "add two digit strings",
and it builds n rows of up to m + n digits each. It is **O(n · (m + n))** time, fine at this size,
but it is more code and more string copying than needed. (Adding `num1` to itself `num2` times is
the truly slow way: `num2` can be close to 10^200.)

## The key insight: every digit product has a fixed place

Skip the rows. Number the `m + n` answer slots from the left, so slot `k` is worth
`10^(m + n - 1 - k)`. Digit `i` of `num1` (from the left) is worth `10^(m - 1 - i)` and digit `j`
of `num2` is worth `10^(n - 1 - j)`. Their product is worth `10^(m + n - 2 - i - j)`, which is the
worth of slot **`i + j + 1`**. So:

1. Add every digit product `num1[i] × num2[j]` into slot `i + j + 1`. A slot may collect several.
2. Walk the slots from right to left, keeping the last digit of each and carrying the rest.

For 456 × 78, each row below is one digit product, placed in its slot:

```grid
collabels: 0 1 2 3 4
rowlabels: "4×7" "4×8" "5×7" "5×8" "6×7" "6×8" sum digit
_ 28 _ _ _
_ _ 32 _ _
_ _ 35 _ _
_ _ _ 40 _
_ _ _ 42 _
_ _ _ _ 48
0 28 67 82 48
3 5 5 6 8
highlight: 7,0 7,1 7,2 7,3 7,4
caption: slot k is worth 10^(4 - k): 28,000 + 6,700 + 820 + 48 = 35,568
```

The carry pass, from the right: slot 4 has 48, so keep 8 and carry 4. Slot 3 has 82 + 4 = 86: keep
6, carry 8. Slot 2 has 67 + 8 = 75: keep 5, carry 7. Slot 1 has 28 + 7 = 35: keep 5, carry 3. Slot 0
gets the 3. The digits read 35568.

```array
label: slots
values: 0 28 67 82 48
caption: after adding every digit product
---
label: slots
values: 0 28 67 86 8
highlight: 4
caption: slot 4: 48 is 8, carry 4 into slot 3
---
label: slots
values: 3 5 5 6 8
caption: after the whole pass: one digit per slot
```

This is the same arithmetic as the paper method, just grouped by column instead of by row.

## The solution

```solution
```

**Why it is correct.** Before the carry pass, the slots already add up to the product. Multiplying
out `num1 × num2` digit by digit gives one term per pair `(i, j)`, the digit product times its
worth, and each term sits in the slot with that worth. Carrying 10 units from one slot into one
unit of the slot to its left never changes the total, and after the pass every slot holds a single
digit, so the slots are the product's decimal digits.

What to watch for:

- **`ord(c) - ord("0")`** turns one character into its digit (`c - '0'` in Java and C++). That's
  allowed: it converts one digit, not the whole string.
- **Slot `i + j + 1`, not `i + j`.** Slot 0 exists for the final carry. Check the index on a
  one-digit example: 5 × 2 puts 10 into slot 1, which carries into slot 0 for "10".
- **Leading zeros.** Slot 0 is 0 whenever the product has `m + n - 1` digits, and every slot is 0
  when a factor is `"0"`. Skip zeros, but stop at the last slot.

## Complexity

- **Time: O(m · n).** One multiplication per pair of digits, 40,000 at 200 digits each, then O(m +
  n) for the carry pass and the string.
- **Space: O(m + n)** for the slots and the answer.

A slot collects at most `min(m, n)` products of at most 81, so at most 16,200: no overflow concern
for an int in Java or C++.

## Pitfalls and variations

- **Carrying inside the double loop.** That works too (keep `total % 10` in slot `i + j + 1` and add
  `total // 10` to slot `i + j` at each step) and is a common way to write it, but the separate
  pass is easier to get right.
- **Returning `"".join(...)` of all slots** gives `"0408"` for Example 1.
- **Follow-up: Add Strings, Add Binary, Plus One.** The same digit-by-digit arithmetic with a carry,
  walking from the right. With the digits in a linked list, it is Add Two Numbers.
- **Follow-up: negative numbers or decimals.** Strip the sign and decide it separately (negative
  exactly when one factor is), or remove the decimal points, multiply, and put the point back with
  as many decimal places as the two factors had together.
- **Follow-up: much bigger numbers.** O(m · n) becomes slow for millions of digits. Karatsuba's
  method multiplies with three half-size products instead of four, O(n^1.585), and FFT-based
  methods are faster still. Python's own `int` switches to Karatsuba for large numbers.
