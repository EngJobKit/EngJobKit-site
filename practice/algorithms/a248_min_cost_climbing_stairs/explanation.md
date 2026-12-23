## Understand the problem

You pay for every stair you stand on, including the one you begin on, and nothing for the top.
Each move climbs one or two stairs, so a route is a set of stairs with no gap of more than one
skipped stair between them, from stair 0 or 1 up to the last stair or the one before it.

| `cost` | Answer | Stairs paid for |
|---|---|---|
| `[5, 12, 4]` | 9 | 0, 2 |
| `[7, 3]` | 3 | 1 |
| `[2, 50, 3, 3, 40, 1, 1, 60, 2]` | 12 | 0, 2, 3, 5, 6, 8 |
| `[9, 1, 9]` | 1 | 1, then two stairs straight to the top |
| `[0, 0, 0, 0]` | 0 | any route |

Edge cases: with two stairs the answer is just the cheaper one (either reaches the top in one
move), and free stairs (`cost[i] = 0`) are allowed.

## Why the cheapest next stair doesn't work

The tempting greedy rule: begin on the cheaper of stairs 0 and 1, then always step to the cheaper
of the next two stairs. On `[1, 2, 100, 1, 100]`:

```array
label: greedy
values: 1 2 100 1 100 top
highlight: 0 1 3
caption: 1, then 2 (cheaper than 100), then 1: total 4
---
label: best
values: 1 2 100 1 100 top
highlight: 1 3
caption: begin on stair 1: 2 + 1 = 3
```

Greedy paid for stair 0 because it was cheap, but beginning on stair 1 skips it altogether. A
choice now changes which stairs you can reach later, so we have to compare whole routes
([greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).

## Brute force: try both moves, recursively

Think about the **last move**. You arrive on stair `i` from stair `i - 1` or from stair `i - 2`,
and you paid that stair's fee before climbing. With `reach(i)` the least you pay to arrive on
stair `i`:

```
reach(0) = reach(1) = 0          (beginning there is free)
reach(i) = min(reach(i - 1) + cost[i - 1], reach(i - 2) + cost[i - 2])
answer   = reach(n)              (the top, n = len(cost))
```

```python
def reach(i: int) -> int:
    if i <= 1:
        return 0  # beginning on stair 0 or 1 costs nothing
    return min(reach(i - 1) + cost[i - 1], reach(i - 2) + cost[i - 2])


answer = reach(len(cost))
```

It's correct, but each call makes two more, and the same stairs are solved again and again:
`reach(n)` asks for `reach(n - 2)` directly and again inside `reach(n - 1)`. Like
[Climbing Stairs](#/algo/problem/a04_climbing_stairs), the call tree grows like the Fibonacci
numbers, about 1.6^n calls: hopeless for 1,000 stairs.

## The key insight: one question per stair

Every call is `reach(i)` for some `i` from 0 to `n`, so there are only `n + 1` different
questions. Which route got you to stair `i` doesn't matter for the rest of the climb, so the
memo key is just `i` ([helper plus memo](#/algo/learn/dynamic-programming/top-down-helper-plus-memo)).
Better still, each `reach(i)` needs only smaller stairs, so fill them from the bottom up
([one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)). For
`cost = [2, 50, 3, 3, 40, 1, 1, 60, 2]`:

```grid
collabels: 0 1 2 3 4 5 6 7 8 top
rowlabels: cost reach
2 50 3 3 40 1 1 60 2 _
0 0 2 _ _ _ _ _ _ _
highlight: 1,2
caption: reach[2] = min(reach[1] + 50, reach[0] + 2) = min(50, 2) = 2
---
collabels: 0 1 2 3 4 5 6 7 8 top
rowlabels: cost reach
2 50 3 3 40 1 1 60 2 _
0 0 2 5 5 8 _ _ _ _
highlight: 1,5
caption: reach[5] = min(reach[4] + 40, reach[3] + 3) = min(45, 8) = 8
---
collabels: 0 1 2 3 4 5 6 7 8 top
rowlabels: cost reach
2 50 3 3 40 1 1 60 2 _
0 0 2 5 5 8 9 9 10 12
highlight: 1,9
caption: reach[top] = min(reach[8] + 2, reach[7] + 60) = min(12, 69) = 12
```

`reach[3]` and `reach[4]` are both 5: each is one move up from stair 2, after paying for
stairs 0 and 2. The 50, the 40 and the 60 are never paid: each one has a cheap stair right
before it to jump from.

Look at what each cell reads: only the two cells just before it. Once `reach[i]` is known,
`reach[i - 2]` is never needed again, so two variables can slide up the staircase instead of a
whole array.

## The solution

```solution
```

Why it's correct: every route to stair `i` makes its last move from `i - 1` or `i - 2`, and the
cheapest such route is the cheapest route to that stair plus its fee. Both of those are already
final when `i` is computed, so by induction every value is the true minimum. With two stairs the
loop runs once and gives `min(cost[1], cost[0])`.

The other common way to write it pays each stair's fee "on it": `pay(i) = cost[i] +
min(pay(i - 1), pay(i - 2))`, answer `min(pay(n - 1), pay(n - 2))`. It's the same recurrence,
shifted by one stair. Pick one meaning for the table and say it out loud before coding, because
mixing the two is the usual off-by-one.

## Complexity

- **Time: O(n).** One `min` of two values per stair.
- **Space: O(1)** with two variables; O(n) for a table or a memo (plus O(n) call stack for the
  top-down version).

## Pitfalls and variations

- **The top is index `n`, not `n - 1`.** Stopping at the last stair forgets that you can jump
  over it: in `[3, 1, 1, 9, 1, 4, 1, 999]` the 999 is never paid.
- **Beginning is free.** `reach(0)` and `reach(1)` are both 0; setting `reach(1) = cost[0]`
  forces every route through stair 0.
- **Greedy steps.** The cheapest next stair fails on `[1, 2, 100, 1, 100]`, as shown above.
- **Recursion without a memo** passes small tests and times out at a few dozen stairs. Python's
  default recursion limit (about 1,000) is also right at the edge for a top-down version with
  1,000 stairs; the loop has no such limit.
- **Return the route**: keep the table, then walk down from the top, each time moving to
  whichever of `i - 1` and `i - 2` produced `reach[i]`.
- **Climb up to `k` stairs per move**: take the minimum over the last `k` values. For large `k`,
  a [monotonic queue](#/algo/learn/patterns/stacks-and-monotonic-stacks) keeps that minimum in
  O(1) per stair, for O(n) overall.
- **Count the routes instead of pricing them**: replace `min` with `+`, which is
  [Climbing Stairs](#/algo/problem/a04_climbing_stairs). Counting adds the choices; optimizing
  keeps the best one.
