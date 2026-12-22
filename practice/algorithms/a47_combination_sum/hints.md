**Hint 1.** Choose one candidate, subtract it from the target, and you have the same problem with
a smaller target. When nothing is left to fill, the choices so far are an answer. That's a
recursion that carries the amount **remaining**.

**Hint 2.** If every step may use any candidate, you find `[3, 4, 5]` in all six of its orders.
Decide on one order in which a combination may be built, so that the other five are never tried.

**Hint 3.** Once you move on to a later candidate, never go back to an earlier one. Pass a
`start` index down, as for the subsets in
[backtracking](#/algo/learn/patterns/backtracking). There, the next call starts at `i + 1`. A
candidate can be used again here, so where should it start?

**Hint 4.** Recurse with `i`, not `i + 1`, and with `remaining - candidates[i]`. Sort the
candidates first: when one is bigger than `remaining`, all the later ones are too, and the loop
can stop. Record a copy of the path when `remaining` is 0.
