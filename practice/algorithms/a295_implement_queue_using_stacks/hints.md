**Hint 1.** A stack hands back the newest value and a queue the oldest. What happens to the
order of the values if you pop every one of them off one stack and push it onto another?

**Hint 2.** Pouring one stack into another reverses it, so the oldest value ends up on top, where
`pop` can reach it. Pouring everything back after each `pop` works, but costs O(n) per call. Do
you ever need to pour back?

**Hint 3.** Keep two stacks for good: `inbox` takes every `push`, and `outbox` serves `pop` and
`peek` with the oldest value on top. Pour `inbox` into `outbox` only when `outbox` is empty.

**Hint 4.** Pouring while `outbox` still has values would put newer values on top of older ones.
Each value is poured at most once in its life, so n calls make at most n pours in total: O(1)
[amortized](#/algo/learn/complexity/amortized-analysis) per call. `empty` must check both stacks.
