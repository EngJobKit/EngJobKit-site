## Understand the problem

This is the addition you learned in school, with one fixed addend: 1. Adding 1 to the last digit
either fits (the digit was 0 to 8) or overflows a 9 into 0 with a carry to the left, which can
repeat. Examples worth saying out loud:

- `[4, 3, 7]` → `[4, 3, 8]`: no carry.
- `[5, 8, 9, 9]` → `[5, 9, 0, 0]`: the carry stops in the middle.
- `[9, 0, 9]` → `[9, 1, 0]`: a 9 that isn't at the end is untouched.
- `[9, 9]` → `[1, 0, 0]`: the result is one digit longer.
- `[0]` → `[1]`.

Ask how long the number can be. Here, 10,000 digits, which settles the next question.

## Brute force: convert to an integer and back

```python
number = int("".join(str(d) for d in digits))
return [int(c) for c in str(number + 1)]
```

It reads well and is O(n) for short inputs, but it doesn't survive the constraints:

- In Java and C++, a `long` holds at most 19 digits. The largest is 9,223,372,036,854,775,807
  (2^63 - 1), and adding 1 to it wraps around to a negative number. A hidden test has exactly
  those digits.
- In Python, integers have no size limit, but `int(...)` refuses a string of more than 4,300
  digits by default (it raises `ValueError`, a guard against very slow conversions), and the
  hidden tests have 5,000 and 10,000.

Even where it works, the interviewer wants to see the carry handled by hand. That's the point of
the question.

## The key insight: only the trailing 9s change

Walk from the last digit to the left with a carry of 1:

- A digit below 9 absorbs the carry: add 1 and stop. Everything to its left stays as it is.
- A 9 becomes 0, and the carry moves one digit left.

So the answer differs from the input in exactly the trailing 9s (now 0s) and the digit just before
them (one higher). Example 2, `[2, 9, 9]`:

```array
label: digits
values: 2 9 9
pointers: i=2
highlight: 2
caption: digits[2] is 9: write 0, carry 1 to the left
---
label: digits
values: 2 9 0
pointers: i=1
highlight: 1
caption: digits[1] is 9: write 0, carry 1 to the left
---
label: digits
values: 2 0 0
pointers: i=0
highlight: 0
caption: digits[0] is 2, below 9: make it 3 and stop
---
label: digits
values: 3 0 0
caption: 299 + 1 = 300
```

If the walk runs off the front, every digit was 9 and is now 0. The answer is a 1 followed by
those zeros:

```array
label: digits
values: 9 9
caption: every digit is 9
---
label: digits
values: 0 0
caption: both become 0, and the carry is still 1 past the first digit
---
label: result
values: 1 0 0
highlight: 0
caption: a new leading 1: one digit longer
```

## The solution

```solution
```

Why it's correct: adding 1 to a number ending in exactly t nines (t may be 0) turns those nines
into zeros and adds 1 to the digit before them, which is below 9 and so doesn't overflow. The loop
does exactly that, and returns as soon as it reaches that digit. If there's no such digit, the
number is 10^n - 1, and the answer is 10^n: a 1 and n zeros.

What to watch for:

- **The all-9s case.** Forgetting it returns `[0, 0]` for `[9, 9]`.
- **Return early.** The loop must stop at the first digit below 9. Without the early return it
  keeps adding 1 to every digit.
- **In place or a copy.** Like the usual answer, this changes `digits` and returns it. If the
  caller needs the original, copy it first; mention the choice.

## Complexity

- **Time: O(n)** in the worst case (all 9s, or a 1 followed by 9s), since the carry may cross
  every digit. On a typical number it stops after one digit: only 1 number in 10 ends in a 9,
  1 in 100 in two 9s, and so on, so the expected number of digits touched is about 1.11.
  Counting up from 0 by repeated +1 costs O(1) per step on average, the same
  [amortized](#/algo/learn/complexity/amortized-analysis) argument as a binary counter.
- **Space: O(1)** extra, except in the all-9s case, which must build a new array of n + 1 digits
  (the output).

## Pitfalls and variations

- **Converting to a built-in integer**: overflow in Java and C++, the 4,300-digit guard in Python.
- **Walking from the front.** The carry starts at the least significant digit, the last one.
- **Leaving the carry behind**, returning `[0, 0]` for `[9, 9]`.
- **Add a whole number, not just 1** (an array plus an integer `k`): keep a general carry,
  `digit + carry`, write `% 10`, carry `// 10`, and keep going until both the digits and the carry
  run out.
- **Add two numbers given as arrays or strings** (decimal or binary): walk both from the end with
  a carry, treating a missing digit as 0, and reverse the collected digits at the end.
- **The same with linked lists**: digits stored in reverse order make it a straight walk from the
  head; digits stored most significant first need a reversal (see
  [Reorder List](#/algo/problem/a40_reorder_list) for reversing in place) or a stack.
- **Minus one** is the mirror: trailing 0s become 9s and borrow from the first nonzero digit, and
  a leading zero that appears (100 - 1 = 099) must be dropped.
- **Multiply two numbers given as strings**: digit i times digit j lands at position i + j, with
  the same carry handling, O(n · m).
