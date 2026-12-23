## Understand the problem

Drawn left-aligned, the triangle is the lower half of a square grid. A path starts at the top,
and each step goes straight down (`j` stays) or down and to the right (`j + 1`). It always ends
on the last row after exactly `n - 1` steps, and we want the smallest total.

| `triangle` | Answer | Path |
|---|---|---|
| `[[3], [6, 2], [5, 9, 4], [1, 8, 7, 2]]` | 11 | 3, 2, 4, 2 |
| `[[1], [2, 3], [8, 9, 1], [9, 9, 9, 1]]` | 6 | 1, 3, 1, 1 |
| `[[-5]]` | -5 | -5 |
| `[[-1], [-2, -3], [-4, -5, -6]]` | -10 | -1, -3, -6 |

Numbers can be negative, so there is no shortcut like "stop early once the sum is too big". The
single-row triangle is a valid input whose answer is its only number.

## Why the cheaper step fails

The tempting greedy rule: from the current position, step to the smaller of the two numbers
below. Example 2 breaks it:

```grid
1 _ _ _
2 3 _ _
8 9 1 _
9 9 9 1
path: 0,0 1,0 2,0 3,0
caption: greedy takes the 2 (cheaper than 3), then can only reach 8s and 9s: 20
---
1 _ _ _
2 3 _ _
8 9 1 _
9 9 9 1
path: 0,0 1,1 2,2 3,3
caption: paying 3 first opens the way to the 1s: 1 + 3 + 1 + 1 = 6
```

A step decides which numbers stay reachable, so a locally cheap step can cost more later. That
is the signature of a DP problem rather than a greedy one
([greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp)).

## Brute force: try every path

Every path is a sequence of `n - 1` choices (down or down-right), so there are 2^(n - 1) of them.
As a recursion, with `best(i, j)` the cheapest way to finish from position `(i, j)`:

```python
def best(i: int, j: int) -> int:
    if i == len(triangle) - 1:
        return triangle[i][j]  # bottom row: nothing left to add
    return triangle[i][j] + min(best(i + 1, j), best(i + 1, j + 1))


answer = best(0, 0)
```

This follows all 2^(n - 1) paths: about a million for 21 rows, and hopeless for 200.

## The key insight: positions are shared, paths aren't

The recursion asks about the same positions over and over. `best(2, 1)` is needed by both
`(1, 0)` and `(1, 1)`, and a position deep in the triangle is reached by many paths (position
`(i, j)` by "i choose j" of them, the numbers of Pascal's triangle). But the cheapest way to
finish from `(i, j)` doesn't depend on how the path got there. So the memo key is the position
`(i, j)`
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)), and there are
only `n(n + 1) / 2` of them: about 20,000 for 200 rows.

`best(i, j)` needs only row `i + 1`, so fill a table from the bottom row upwards, like the
[grid DPs](#/algo/learn/dynamic-programming/two-sequences-and-grids). For Example 1:

```grid
_ _ _ _
_ _ _ _
_ _ _ _
1 8 7 2
caption: bottom row: the cheapest finish is the number itself
---
_ _ _ _
_ _ _ _
6 16 6 _
1 8 7 2
highlight: 2,1
caption: row 2: 9 + min(8, 7) = 16, and 5 + min(1, 8) = 6, 4 + min(7, 2) = 6
---
_ _ _ _
12 8 _ _
6 16 6 _
1 8 7 2
highlight: 1,1
caption: row 1: 2 + min(16, 6) = 8, and 6 + min(6, 16) = 12
---
11 _ _ _
12 8 _ _
6 16 6 _
1 8 7 2
path: 0,0 1,1 2,2 3,3
caption: apex: 3 + min(12, 8) = 11. Follow the smaller child to recover the path
```

## One row is enough

Row `i` of the table reads only row `i + 1`, and computing entry `j` reads entries `j` and
`j + 1` below it. So a single array, started as a copy of the bottom row, can be overwritten in
place from left to right: writing `best[j]` destroys the old `best[j]`, which no later `j` in the
same row needs ([bottom-up tables](#/algo/learn/dynamic-programming/bottom-up-tables)). The array
shrinks by one useful entry per row, and `best[0]` ends up as the answer. That answers the
follow-up: O(n) extra space.

## The solution

```solution
```

**Why it's correct.** By induction from the bottom: on the last row `best[j]` is the number
itself, the only way to finish. If `best` holds the true cheapest finishes for row `i + 1`, then
the cheapest finish from `(i, j)` pays `triangle[i][j]` and continues optimally from whichever of
its two children is cheaper, which is exactly what the update computes. After row 0, `best[0]` is
the cheapest path from the apex.

Working from the bottom up also avoids the edge cases of the top-down direction. Going down from
the apex, position `(i, 0)` has only one parent and position `(i, i)` has only one parent, so the
recurrence needs special cases at both edges, and the answer is the minimum over the whole last
row instead of a single cell.

## Complexity

- **Time: O(n²)**, where `n` is the number of rows: one update per number, `n(n + 1) / 2` in all.
  That's linear in the size of the input.
- **Space: O(n)** extra for the one row. The memoized recursion uses O(n²) for the memo and
  O(n) for the call stack (at most 200 deep, fine in every language).

## Pitfalls and variations

- **Greedy.** Fails on Example 2, and on a triangle where a cheap first step leads into a wall of
  large numbers.
- **Aliasing the input.** `best = triangle[-1]` without a copy makes the loop overwrite the
  caller's last row. Copy it, or say clearly that you modify the input in place (which uses O(1)
  extra space and is sometimes accepted).
- **Top-down without care for the edges.** Reading `dp[i - 1][j]` for `j = i`, or
  `dp[i - 1][j - 1]` for `j = 0`, runs off the previous row (and in Python, index -1 quietly
  reads the *last* element). Bottom-up has no edges to guard.
- **Return the path**: keep the full table, then walk down from the apex, each time stepping to
  the child with the smaller `best`.
- **Largest sum instead**: replace `min` with `max`.
- **Minimum falling path in a square grid**: each step goes down-left, down or down-right, and
  the path may start anywhere in the top row. The same bottom-up idea, with three children and
  the boundary columns handled.
- **Count the paths**: replace the `min` and the addition with a sum of the two children's counts;
  the counts are Pascal's triangle, `2^(n - 1)` in total.
