## Understand the problem

The standard numeral is written one decimal place at a time, from the thousands down, and each
digit follows the same four-case rule with that place's symbols (I/V/X for the ones, X/L/C for
the tens, C/D/M for the hundreds, M alone for the thousands).

| `num` | Answer | Why |
|---|---|---|
| 4 | `"IV"` | a 4 is one-then-five, not `"IIII"` |
| 9 | `"IX"` | a 9 is one-then-ten, not `"VIIII"` |
| 14 | `"XIV"` | X, then IV |
| 49 | `"XLIX"` | XL + IX; `"IL"` (50 - 1) is not allowed |
| 99 | `"XCIX"` | XC + IX; `"IC"` is not allowed either |
| 3608 | `"MMMDCVIII"` | the zero tens digit writes nothing |
| 3999 | `"MMMCMXCIX"` | the largest numeral |

The range is what makes the problem small: 1 to 3999 means at most three M's, and the longest
answer (3888, `"MMMDCCCLXXXVIII"`) is 15 characters. Ask about the range out loud: there is no
numeral for 0, and 4000 and up need notation (a bar over a symbol multiplies it by 1000) that
plain text can't show.

## Brute force: one digit at a time

The statement's rule translates directly into code. Pull out each digit, then write it with its
place's one, five and ten symbols:

```python
def digit_to_roman(d: int, one: str, five: str, ten: str) -> str:
    if d == 9:
        return one + ten
    if d >= 5:
        return five + one * (d - 5)
    if d == 4:
        return one + five
    return one * d


def int_to_roman(num: int) -> str:
    return (
        digit_to_roman(num // 1000, "M", "", "")  # at most 3, so five and ten aren't needed
        + digit_to_roman(num // 100 % 10, "C", "D", "M")
        + digit_to_roman(num // 10 % 10, "X", "L", "C")
        + digit_to_roman(num % 10, "I", "V", "X")
    )
```

This is correct and runs in **O(1)**: four digits, a few operations each. An even blunter version
hard-codes the 30 nonempty digit spellings in four lists (`["", "I", "II", ..., "IX"]` for the
ones, and so on) and concatenates four lookups. Interviewers accept both. There is no slow
approach to beat (every method writes at most 15 symbols), so the tests check correctness only.

What both versions cost is case analysis: four branches whose boundaries (`d == 9` before
`d >= 5`, the `d - 5` repeats) are easy to get wrong under time pressure. The next idea removes
the cases.

## The key insight: greedy, with the pairs as extra symbols

Think of the symbols as coins and pay out `num` with the largest coin that still fits, again and
again. With only the seven symbols, that writes 4 as `IIII`. The fix is to add the six
subtractive pairs as coins of their own: CM (900), CD (400), XC (90), XL (40), IX (9) and IV (4).
With these 13 values in decreasing order, the
[greedy](#/algo/learn/patterns/greedy) payout is exactly the standard numeral.

Here is 1776. The pointer walks down the 13 values; dimmed values are done:

```array
label: value
values: 1000 900 500 400 100 90 50 40 10 9 5 4 1
pointers: v=0
highlight: 0
caption: 1776 >= 1000: write M, 776 left
---
label: value
values: 1000 900 500 400 100 90 50 40 10 9 5 4 1
pointers: v=2
highlight: 2
dim: 0 1
caption: 776 < 900, skip CM. 776 >= 500: write D, 276 left. Out: MD
---
label: value
values: 1000 900 500 400 100 90 50 40 10 9 5 4 1
pointers: v=4
highlight: 4
dim: 0..3
caption: skip CD. 100 fits twice: write CC, 76 left. Out: MDCC
---
label: value
values: 1000 900 500 400 100 90 50 40 10 9 5 4 1
pointers: v=8
highlight: 6 8
dim: 0..5 7
caption: skip XC, write L (26 left), skip XL, write XX (6 left). Out: MDCCLXX
---
label: value
values: 1000 900 500 400 100 90 50 40 10 9 5 4 1
pointers: v=12
highlight: 10 12
dim: 0..9 11
caption: skip IX, write V (1 left), skip IV, write I (0 left). Out: MDCCLXXVI
```

The pairs earn their place on 49. The seven-symbol greedy gives `XXXXVIIII`; with the pairs, 49
is XL (9 left), then IX:

```mermaid
flowchart LR
  A["49"] -->|"XL (40)"| B["9"]
  B -->|"IX (9)"| C["0: XLIX"]:::good
  A2["49"] -->|"X four times"| B2["9"]
  B2 -->|"V, then I four times"| C2["0: XXXXVIIII"]:::bad
```

**Why greedy gives the standard form.** Look at the five values from 1000 to 100 (M, CM, D, CD,
C). Once they are used, less than 100 is left: what remains is exactly the last two digits, and
the hundreds digit `d` was written as:

- `d = 9`: CM fits, and afterwards less than 100 is left, so nothing else of this place fits.
- `d` from 5 to 8: CM doesn't fit but D does. CD no longer fits (at most 399 is left), and C fits
  `d - 5` times.
- `d = 4`: only CD fits, once.
- `d` from 1 to 3: only C fits, `d` times.

That is the statement's four-case rule, case for case. The tens and ones work the same way with
their own five values, and the thousands are just M repeated. The case analysis didn't disappear;
it moved into the choice of values.

Greedy is not always safe for "pay with the fewest coins": with coins 1, 3 and 4, greedy pays 6
as 4 + 1 + 1 when 3 + 3 is shorter, which is why [Coin Change](#/algo/problem/a05_coin_change)
needs dynamic programming (see [greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).
Here the values are designed so that each place is settled before the next one starts, and we
just argued that greedy matches the definition.

## The solution

```solution
```

The list must be in **decreasing** order and must include the pairs. The `while` loop takes a
value up to three times (M, C, X and I are the only values that ever repeat); every other value is
taken at most once.

## Complexity

- **Time: O(1).** The loop visits 13 values and writes at most 15 symbols. If you want a bound in
  terms of the input: O(number of symbols written), which grows with `num / 1000` past the
  usual range.
- **Space: O(1)** besides the answer: a fixed table of 13 entries.

## Pitfalls and variations

- **Forgetting the pairs** gives `IIII` and `VIIII`.
- **The table out of order.** If IV came before V, 6 would be written IV + II = `"IVII"`. Keep it
  sorted from largest to smallest.
- **Building the string with `+=` in a loop.** Python and Java strings are immutable, so each `+=`
  copies everything so far. With 15 characters it doesn't matter, but appending to a list (or a
  `StringBuilder` in Java) and joining once is the habit an interviewer wants to see.
- **Storing the table in a hash map.** A Python dict keeps insertion order, so iterating it works,
  but a Java `HashMap` has no order at all. Use parallel arrays or a list of pairs.
- **Numbers of 4000 or more** (a follow-up): ask what notation to use. Repeating M (`"MMMM"`) keeps
  the same code working; the overline form needs its own symbols.
- **The reverse direction** is [Roman to Integer](#/algo/problem/a65_roman_to_integer). Together
  they validate a numeral: it is valid exactly when converting it to an integer and back gives the
  same string.
