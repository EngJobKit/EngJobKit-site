**Hint 1.** How many strings are there? Each digit picks one of its key's letters independently,
so multiply: `"43"` gives 3 × 3 = 9, and `"79"` gives 4 × 4 = 16. Four digits give at most 256.

**Hint 2.** For exactly two digits, two nested loops would do: one over the first key's letters,
one over the second's. But the number of digits changes from input to input, so the number of
loops can't be written down in advance. What can stand in for "one more nested loop"?

**Hint 3.** A recursive call. `backtrack(i)` chooses the letter for digit `i`: it loops over that
key's letters, appends each one to the path, calls `backtrack(i + 1)`, and pops it. When `i`
equals `len(digits)`, the path is a complete string. See
[backtracking](#/algo/learn/patterns/backtracking).

**Hint 4.** Keep the letters in a list indexed by digit (`keys[2] = "abc"` up to
`keys[9] = "wxyz"`), and record `"".join(path)` at the bottom. Check for empty `digits` first:
otherwise the search records the empty string once and returns `[""]`.
