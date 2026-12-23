**Hint 1.** Converting the digits to an integer, adding 1 and converting back can't hold 10,000
digits in a 64-bit integer, and interviewers want the digit arithmetic anyway. Do it the way you
would on paper.

**Hint 2.** Start at the last digit. If it's less than 9, add 1 to it and you're done: nothing
else changes.

**Hint 3.** If it's a 9, it becomes 0 and a carry of 1 moves one digit to the left, where the same
question repeats. So the answer changes exactly the trailing 9s (to 0s) and the digit before them
(+1).

**Hint 4.** If the carry moves past the first digit, every digit was 9, and they're all 0 now. The
answer is a 1 followed by those zeros: one digit longer than the input.
