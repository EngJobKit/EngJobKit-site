## Understand the problem

This is the Fibonacci sequence with three terms in the sum instead of two. The definition gives
the recurrence and the base cases directly, so the problem is mostly about computing it
efficiently.

| `n` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `T(n)` | 0 | 1 | 1 | 2 | 4 | 7 | 13 | 24 | 44 | 81 | 149 |

Edge cases: `n = 0`, 1 and 2 are given, not computed, and code that starts its loop at 3 must
still return them. At the top of the range, `T(37) = 2,082,876,103` is just under 2^31, so the
answer fits in a 32-bit `int` in Java and C++ (`T(38)` would not).

## Brute force: the definition as recursion

```python
def t(n: int) -> int:
    if n < 3:
        return [0, 1, 1][n]  # the three starting values
    return t(n - 1) + t(n - 2) + t(n - 3)
```

It's correct and reads like the definition, but every call makes three more, and most of them
repeat work. For `n = 5` the highlighted calls are all repeats:

```mermaid
flowchart TD
  A["t(5)"] --> B["t(4)"]
  A --> C["t(3)"]
  A --> D["t(2)"]
  B --> E["t(3)"]
  B --> F["t(2)"]
  B --> G["t(1)"]
  E --> H["t(2)"]
  E --> I["t(1)"]
  E --> J["t(0)"]
  C --> K["t(2)"]
  C --> L["t(1)"]
  C --> M["t(0)"]
  class C,D,F,G,K,L,M warn
```

The number of calls grows like the answer itself, about 1.84^n
([recursion complexity](#/algo/learn/complexity/recursion)): tens of millions for `n = 30` and
billions for `n = 37`. Far too slow.

## The key insight: only n + 1 different questions

However big the call tree gets, every call is `t(k)` for some `k` from 0 to `n`. Store each answer
the first time it's computed, and every repeat becomes a lookup
([helper plus memo](#/algo/learn/dynamic-programming/top-down-helper-plus-memo)):

```python
class Solution:
    def tribonacci(self, n: int) -> int:
        return self.t(n, {})

    def t(self, n: int, memo: dict[int, int]) -> int:
        if n < 3:
            return [0, 1, 1][n]
        if n not in memo:
            memo[n] = self.t(n - 1, memo) + self.t(n - 2, memo) + self.t(n - 3, memo)
        return memo[n]
```

That's (n + 1 keys) × O(1) work = **O(n)**. The memo is filled from small `k` to large, so the
same values can be computed in that order directly, with no recursion at all
([bottom-up tables](#/algo/learn/dynamic-programming/bottom-up-tables)):

```array
label: T
values: 0 1 1 _ _ _
highlight: 0 1 2
caption: the three starting values
---
label: T
values: 0 1 1 2 _ _
pointers: k=3
highlight: 0 1 2
caption: T[3] = 0 + 1 + 1 = 2
---
label: T
values: 0 1 1 2 4 _
pointers: k=4
highlight: 1 2 3
caption: T[4] = 1 + 1 + 2 = 4
---
label: T
values: 0 1 1 2 4 7
pointers: k=5
highlight: 2 3 4
dim: 0 1
caption: T[5] = 1 + 2 + 4 = 7; cells 0 and 1 will never be read again
```

The highlighted window of three cells slides one step to the right each time, and everything
behind it is dead. So three variables are enough.

## The solution

```solution
```

The tuple assignment `a, b, c = b, c, a + b + c` evaluates the whole right-hand side first, so
the new `c` uses the old `a`, `b` and `c`. Assigning them one by one (`a = b`, then `b = c`, then
`c = a + b + c`) would add already-shifted values. Java and C++ have no tuple assignment, which is
why their versions compute `next` first.

For `n = 1` and `n = 2` the loop doesn't run and the starting `c = 1` is returned; `n = 0` is the
only case that needs its own `return`.

## Complexity

| Approach | Time | Space |
|---|---|---|
| Plain recursion | O(1.84^n) | O(n) call stack |
| Top-down with a memo | O(n) | O(n) memo + O(n) call stack |
| Bottom-up list | O(n) | O(n) |
| Three variables | O(n) | O(1) |

With `n <= 37` the fast versions do a few dozen additions.

## Pitfalls and variations

- **Plain recursion.** It passes the small tests and times out around `n = 30`. Say the
  exponential cost out loud, then add the memo.
- **Base cases.** `T(0) = 0`, not 1. Returning 1 for every `n < 3` shifts the whole sequence.
- **Overflow past the range.** In Java and C++, `T(38)` overflows an `int`. Here the constraints
  stop at 37; without them, use `long` (good up to `T(73)`) or return the answer modulo a
  prime.
- **Precomputing.** With only 38 possible inputs, a lookup table is a legitimate answer to
  mention, though the interviewer wants to see the recurrence.
- **Huge `n`, answer modulo 10^9 + 7**: the loop is O(n). For O(log n), raise the 3×3 matrix
  `[[1, 1, 1], [1, 0, 0], [0, 1, 0]]` to the n-th power by repeated squaring: each
  multiplication moves the window of three values forward by that many steps.
- **The same shape elsewhere**: [Climbing Stairs](#/algo/problem/a04_climbing_stairs) with moves
  of 1, 2 or 3 steps adds the previous three counts exactly like this, and
  [Domino and Tromino Tiling](#/algo/problem/a254_domino_and_tromino_tiling) is a recurrence that
  reaches three steps back.
