## Understand the problem

Every balloon gets burst exactly once, and what it earns depends on which balloons are still
beside it at that moment. So the only thing we choose is the order. A side with no balloon left
counts as 1, which is the same as imagining a balloon worth 1 just past each end that never
bursts.

| `nums` | Answer | A best order |
|---|---|---|
| `[4, 1, 6, 2]` | 84 | 1 (24), 6 (48), 2 (8), 4 (4) |
| `[9, 9]` | 90 | either 9 (81), then the other (9) |
| `[3, 0, 7]` | 28 | 0 (0), 3 (21), 7 (7) |
| `[7]` | 7 | `1 × 7 × 1` |
| `[3, 5]` | 20 | 3 first (15), then 5 (5); 5 first gives only 18 |
| `[0, 0, 0, 0]` | 0 | every product has a 0 in it |

Order matters a lot. On `[4, 1, 6, 2]`, bursting left to right earns 4 + 6 + 12 + 2 = 24, and the
best order earns 84. The good orders keep the big numbers alive so they can multiply each other,
and get rid of small balloons (and zeros) early, while they sit between big ones.

## Brute force: try every order

Pick the next balloon to burst in every possible way, recursively, and keep the best total. That
is `n!` orders, each simulated in O(n): **O(n · n!)**, hopeless beyond about 10 balloons.
Memoizing on the set of balloons left helps a little, but there are still `2^n` sets: with 300
balloons that's far more than the number of atoms in the universe.

Greedy rules don't rescue it. "Smallest balloon first" looks sensible, but on `[4, 1, 6, 2]` it
bursts the 1 (24), then the 2 (6 × 2 × 1 = 12), then the 4 (1 × 4 × 6 = 24) and the 6 (6), for
66 instead of 84. Every choice changes who neighbors whom later, so the choices interact, which
points to dynamic programming ([greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).

## Why "which balloon goes first" doesn't split the problem

The usual DP move is to make one choice and recurse on what's left. Choose the first balloon to
burst, say the 1 in `[4, 1, 6, 2]`. We'd like the rest to be two separate problems, `[4]` on the
left and `[6, 2]` on the right. But it isn't: the moment the 1 is gone, the 4 and the 6 are
neighbors, so what the left part earns depends on the right part and the other way around.

```array
label: before
values: 4 1 6 2
highlight: 1
caption: burst the 1 first...
---
label: after
values: 4 6 2
highlight: 0 1
caption: ...and the 4 and the 6 now touch: the two sides aren't independent
```

The subproblem "whatever is left after some bursts" can be any subset of balloons, which is the
`2^n` memo again.

## The key insight: choose the balloon that bursts last

Turn it around. Look at a stretch of balloons strictly between two positions `left` and `right`
that are still standing, and ask which balloon in the stretch bursts **last**. Call it `k`.

- Until the very end, `k` is still there. It works like a wall: every balloon between `left` and
  `k` only ever has neighbors from `left` to `k`, and every balloon between `k` and `right` only
  from `k` to `right`. The two sides never meet, so they are separate problems of the same kind.
- When `k` finally bursts, everything else in the stretch is gone, so its neighbors are exactly
  `left` and `right`: it earns `vals[left] × vals[k] × vals[right]`.

Pad the row with a 1 at each end (`vals = [1] + nums + [1]`), so the whole problem is the stretch
between the two padding balloons, positions `0` and `n + 1`, which never burst. Then:

```
best(left, right) = 0                                       if right == left + 1
best(left, right) = max over left < k < right of
                    best(left, k) + best(k, right) + vals[left] * vals[k] * vals[right]
```

```array
label: vals
values: 1 4 1 6 2 1
pointers: left=0 k=3 right=5
highlight: 3
caption: if the 6 bursts last, the 4 and the 1 never meet the 2
---
label: vals
values: 1 4 1 6 2 1
pointers: left=0 k=1 right=5
highlight: 1
caption: the best choice: the 4 bursts last, earning 1 × 4 × 1 = 4 at the end
```

The subproblems are now just pairs of positions: about `n² / 2` of them. That's the trick worth
remembering: when choosing the first move leaves pieces that interact, try choosing the last move
instead, so that the pieces are fixed while you solve them. The memo key is the pair of walls
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)).

Top-down, with a memo, it is a direct translation:

```python
from functools import cache


class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        vals = [1, *nums, 1]

        @cache
        def best(left: int, right: int) -> int:
            most = 0  # nothing between them: no coins
            for k in range(left + 1, right):  # k bursts last between left and right
                coins = best(left, k) + best(k, right) + vals[left] * vals[k] * vals[right]
                most = max(most, coins)
            return most

        return best(0, len(vals) - 1)
```

The recursion is at most `n + 1` calls deep (each call narrows the stretch), so it stays well
inside any stack.

## Bottom-up: fill the table by gap

`best[left][right]` reads only shorter stretches, `best[left][k]` and `best[k][right]`, so fill
the table in order of the gap `right - left`: first gap 2 (one balloon between), then gap 3, and
so on up to the whole row ([bottom-up tables](#/algo/learn/dynamic-programming/bottom-up-tables)).
Here it is for Example 1, with `vals = [1, 4, 1, 6, 2, 1]`. Rows are `left`, columns are `right`,
and the cells next to the diagonal are 0 because nothing lies between adjacent positions:

```grid
collabels: 0 1 2 3 4 5
rowlabels: 0 1 2 3 4 5
_ 0 4 _ _ _
_ _ 0 24 _ _
_ _ _ 0 12 _
_ _ _ _ 0 12
_ _ _ _ _ 0
_ _ _ _ _ _
highlight: 1,3
caption: gap 2: best[1][3] = 4 × 1 × 6 = 24, the 1 between the 4 and the 6
---
collabels: 0 1 2 3 4 5
rowlabels: 0 1 2 3 4 5
_ 0 4 48 _ _
_ _ 0 24 72 _
_ _ _ 0 12 18
_ _ _ _ 0 12
_ _ _ _ _ 0
_ _ _ _ _ _
highlight: 1,4 1,3 3,4
caption: best[1][4]: the 6 last gives 24 + 0 + 4 × 6 × 2 = 72 (the 1 last gives 20)
---
collabels: 0 1 2 3 4 5
rowlabels: 0 1 2 3 4 5
_ 0 4 48 80 84
_ _ 0 24 72 80
_ _ _ 0 12 18
_ _ _ _ 0 12
_ _ _ _ _ 0
_ _ _ _ _ _
highlight: 0,5 0,1 1,5
caption: best[0][5] = 0 + 80 + 1 × 4 × 1 = 84, with the 4 burst last
```

Reading the choices back down the table gives the order in reverse: the 4 is last overall; inside
`(1, 5)` the 2 is last (`72 + 0 + 4 × 2 × 1 = 80`); inside `(1, 4)` the 6 is last; and inside
`(1, 3)` only the 1 is left. So the bursts go 1, 6, 2, 4, the order from the statement.

## The solution

```solution
```

Why it's correct: in any order of bursts, some balloon `k` in the stretch goes last, and the
bursts on its left and on its right never affect each other, so the best total with `k` last is
the best for the left side plus the best for the right side plus `k`'s own coins. Taking the
maximum over every `k` covers every possible order. By induction on the gap, each cell holds the
true best for its stretch.

What to watch for:

- **The bounds are exclusive.** `left` and `right` are walls that are still standing, not
  balloons to burst. Mixing up inclusive and exclusive bounds is the usual bug: write down what a
  cell means before coding the loops.
- **Fill order.** Looping `left` from 0 upwards and `right` from `left + 2` upwards would read
  `best[k][right]` before it is computed. Loop by gap, or loop `left` downwards from the end and
  `right` upwards from `left + 2`.
- **The padding is part of the answer.** The last balloon overall earns `1 × v × 1`, and that comes
  from the two padding 1s, so the answer is `best[0][n + 1]`, not a cell between real balloons.

## Complexity

- **Time: O(n³).** There are about `n² / 2` pairs `(left, right)`, and each tries up to `n` values
  of `k`. The exact count is about `n³ / 6` steps: 4.5 million for 300 balloons, a fraction of a
  second even in Python.
- **Space: O(n²)** for the table, about 90,000 cells for 300 balloons. The top-down version needs
  the same for its memo, plus O(n) of call stack.

## Pitfalls and variations

- **Splitting on the first burst.** It feels natural and gives subproblems that aren't
  independent. If your recurrence needs to know which balloons outside the stretch are gone, the
  split is wrong.
- **Greedy orders** (smallest first, largest product first) fail on small examples. Show one
  counterexample, then move to the DP.
- **Zeros.** A 0 earns nothing and only spoils its neighbors' products, so dropping every 0 before
  the DP is a safe speed-up. The DP handles zeros anyway.
- **Overflow.** With values up to 100 the answer stays under about 3 × 10^8, so 32-bit integers
  are enough. With larger values, use 64-bit sums.
- **Return the order**: store the best `k` for each cell and recurse: `k` goes last, after the
  orders for `(left, k)` and `(k, right)`.
- **Other interval DPs** have the same shape: choose the split point inside a range, and the
  pieces are smaller ranges. Matrix chain multiplication (choose the last multiplication),
  cutting a stick at given marks for the least total cost (choose the first cut, which here *does*
  split cleanly), and triangulating a polygon for the least score (choose the triangle on one
  edge) all fill an O(n²) table with O(n) work per cell.
