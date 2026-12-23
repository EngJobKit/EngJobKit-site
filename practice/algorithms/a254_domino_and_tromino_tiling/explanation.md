## Understand the problem

Count the ways to cover a 2×n board with dominoes (2 cells) and L-trominoes (3 cells), any
rotation allowed. Drawing the small boards is the fastest way in. Here are all five tilings of
the 2×3 board, one letter per tile:

```grid
A B C
A B C
caption: three upright dominoes
---
A B B
A C C
caption: upright, then two flat
---
A A C
B B C
caption: two flat, then upright
---
A A B
A B B
caption: two trominoes locked together
---
A B B
A A B
caption: the same pair, flipped
```

| `n` | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| tilings | 1 | 2 | 5 | 11 | 24 | 53 | 117 |

Trominoes always come in pairs on this board: one tromino leaves a single cell sticking out,
and only another tromino (possibly after a run of flat dominoes) can square it off again. The
counts more than double with every column, so they pass 10^9 + 7 at `n = 28`, which is why the
answer is taken modulo that prime.

## Brute force: place tiles one at a time

Find the first empty cell (column by column, top to bottom), try every tile that fits there, and
recurse until the board is full. It is correct, and it is how the tests' brute force works, but
without remembering anything it explores every tiling one by one: more than 2^n of them. For
`n = 1000` the count has over 300 digits.

## The key insight: the edge of the covered part has only two shapes

Build a tiling from left to right and look at the boundary between the covered and uncovered
cells. Because every tile spans at most two columns, the boundary is always one of:

- **flat**: the first `k` columns are covered exactly;
- **notched**: the first `k` columns are covered, plus one cell of column `k` (top or bottom).

So two counts describe every state
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)):

- `full[k]`: the ways to cover exactly the first `k` columns;
- `part[k]`: the ways to cover the first `k` columns plus the **top** cell of column `k`. The
  bottom version is its mirror image, so it has the same count.

Now look at the tile that covers the last cell. For a flat board of `k` columns (`#` marks the
smaller board that was covered before):

```grid
# # # A
# # # A
caption: an upright domino: the rest is full[k - 1]
---
# # A A
# # B B
caption: two flat dominoes: the rest is full[k - 2]
---
# # A A
# # # A
caption: a tromino: the rest sticks out at the bottom, part[k - 2]
---
# # # A
# # A A
caption: the mirrored tromino: the rest sticks out at the top, part[k - 2]
```

```
full[k] = full[k - 1] + full[k - 2] + 2 × part[k - 2]
```

For a notched board (the top cell of column `k` sticking out, `_` still empty), the cell
sticking out is covered by:

```grid
# # A A
# # A _
caption: a tromino over column k - 1: the rest is full[k - 1]
---
# # A A
# # # _
caption: a flat domino on top: the rest is notched at the bottom, part[k - 1]
```

```
part[k] = full[k - 1] + part[k - 1]
```

The base cases: `full[0] = 1` (an empty board has one tiling: place nothing), `full[1] = 1`, and
`part[0] = 0`, since a lone cell can't be covered. Filling both rows left to right
([one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)):

```grid
collabels: 0 1 2 3 4 5 6 7
rowlabels: full part
1 1 2 5 11 _ _ _
0 1 2 4 9 _ _ _
highlight: 0,4
path: 0,3 0,4
caption: full[4] = full[3] + full[2] + 2 × part[2] = 5 + 2 + 4 = 11
---
collabels: 0 1 2 3 4 5 6 7
rowlabels: full part
1 1 2 5 11 24 53 117
0 1 2 4 9 20 44 97
highlight: 0,7
caption: full[7] = 53 + 24 + 2 × 20 = 117
```

Each step does O(1) work, so the whole table takes O(n).

## The solution

```solution
```

**Why it's correct.** Every tiling of a flat board of `k` columns has exactly one tile covering
the bottom-right cell. It is an upright domino, a flat domino (and then the top-right cell is
also a flat domino), or a tromino whose shape leaves a notch in column `k - 2`. These cases don't
overlap, and removing that tile leaves a board counted by `full[k - 1]`, `full[k - 2]` or one of
the two `part[k - 2]` shapes. The same reasoning on the cell sticking out gives `part[k]`. By
induction both tables are exact; reducing modulo 10^9 + 7 after each step keeps them exact modulo
that number, because sums and doublings commute with taking remainders.

> **Interview tip.** Draw the boundary shapes before writing any recurrence. Once you see that
> the frontier is always flat or notched, each recurrence is just "what covers the last cell?"

## One recurrence instead of two

The two counts can be folded together. Subtract the `full` recurrence at `k - 1` from the one at
`k`, and use `part[k - 2] - part[k - 3] = full[k - 3]`:

```
full[k] = 2 × full[k - 1] + full[k - 3]
```

Check: `full[4] = 2 × 5 + 1 = 11` and `full[5] = 2 × 11 + 2 = 24`. With three variables this is
O(1) space. It's a fine closing remark, but in an interview derive the two-state version first:
the folded formula is hard to justify on the spot, and guessing it from the first few values is
risky.

## Complexity

- **Time: O(n).** Two additions and two remainders per column.
- **Space: O(n)** for the two tables, or O(1) keeping only the last two values of each, or
  the last three values of the folded recurrence.

## Pitfalls and variations

- **Forgetting the mirror image.** Using `part[k - 2]` once instead of twice gives 4 for `n = 3`
  instead of 5.
- **Taking the modulus only at the end.** In Python the numbers grow to hundreds of digits (slow,
  not wrong); in Java and C++ they overflow. In those languages use `long` / `long long`,
  because `full + full + 2 × part` can reach about 4 × 10^9 before the remainder.
- **Base cases.** `full[0] = 1`, not 0: the empty board is one way, and `full[2]` depends on it.
  Writing the loop from `k = 2` with `full[1]` and `part[1]` set handles `n = 1` too.
- **Deep recursion.** A top-down version with a memo recurses about `n = 1000` calls deep, close
  to Python's default limit and to what the browser allows for Java and C++. The loop has no such
  limit.
- **Dominoes only**: drop the `part` terms and you get `full[k] = full[k - 1] + full[k - 2]`,
  the Fibonacci numbers, which is [Climbing Stairs](#/algo/problem/a04_climbing_stairs) in
  disguise.
- **Wider boards** (3×n, or m×n with small m): the frontier has more shapes, so number them with a
  bit mask of which cells in the next column are already covered ("broken profile" DP). This
  problem is the case m = 2, where the only masks are "nothing covered" and "one cell covered".
- **Huge n** (say 10^18): the folded recurrence is linear, so raise its 3×3 matrix to the n-th
  power by repeated squaring, in O(log n) multiplications.
