**Hint 1.** Trying every digit in every empty cell and checking the board at the end is hopeless:
50 empty cells give 9^50 boards. Check each digit *as you write it*, against its row, its column
and its box, and never go on from a board that already breaks a rule.

**Hint 2.** That's [backtracking](#/algo/learn/patterns/backtracking): pick an empty cell, try each
digit that fits, and recurse to fill the rest. If the recursion fails, erase the digit and try the
next one; if no digit fits, return `False` so the caller changes *its* choice. Return `True` as
soon as the board is full, and pass that straight back up without erasing anything.

**Hint 3.** Make the check O(1). Keep a set of used digits for each row, each column and each box,
filled from the givens at the start. Cell `(r, c)` belongs to box `(r // 3) * 3 + c // 3`. Writing
a digit adds it to three sets; erasing it removes it from the same three.

**Hint 4.** Filling cells in reading order works on most puzzles but can be very slow on a few.
Before each step, pick the empty cell with the **fewest** digits left: a cell with one option costs
no guess, and a cell with none is a dead end you find right away.
