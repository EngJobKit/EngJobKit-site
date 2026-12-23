**Hint 1.** Split the number into its places: 1776 is 1000 + 700 + 70 + 6, and each part is written
on its own (M, DCC, LXX, VI). The answer is those pieces joined in order.

**Hint 2.** Another way to see it: repeatedly take the largest value that still fits, write its
symbol and subtract it, like paying with the largest coins first. With only the seven symbols,
this writes 4 as IIII and 9 as VIIII, which is wrong.

**Hint 3.** Fix that by treating the six subtractive pairs as symbols of their own: CM is worth 900,
CD 400, XC 90, XL 40, IX 9 and IV 4. Now there are 13 values, and "largest value that fits"
produces exactly the standard numeral.

**Hint 4.** Keep the 13 (value, symbol) pairs in decreasing order: 1000 M, 900 CM, 500 D, 400 CD,
100 C, 90 XC, 50 L, 40 XL, 10 X, 9 IX, 5 V, 4 IV, 1 I. For each one, while `num >= value`, append
the symbol and subtract the value. Join the pieces at the end.
