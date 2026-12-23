**Hint 1.** The definition is already a recursion. Write it down, and then count how many times
`T(n - 3)` gets computed when you ask for `T(n)`.

**Hint 2.** `T(n)` asks for `T(n - 1)`, `T(n - 2)` and `T(n - 3)`, and `T(n - 1)` asks for
`T(n - 2)` and `T(n - 3)` again. The calls nearly double at every level, but there are only
`n + 1` different questions. Store each answer the first time (a memo keyed by `n`).

**Hint 3.** Or skip the recursion: fill a list from `T(0)` upwards, each entry the sum of the
three before it. Handle `n = 0`, 1 and 2 before the loop.

**Hint 4.** Each number needs only the previous three, so three variables that slide forward are
enough: O(n) time and O(1) space.
