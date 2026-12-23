## Understand the problem

This is [N-Queens](#/algo/problem/a211_n_queens) with a number for an answer: how many ways are
there to place `n` non-attacking queens? As there, each row holds exactly one queen, and so does
each column, so a placement is a list of `n` different column numbers whose queens also avoid
each other's diagonals.

| `n` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| placements | 1 | 0 | 0 | 2 | 10 | 4 | 40 | 92 | 352 | 724 |

Edge cases: one queen on one square is a placement, so `n = 1` gives 1, and `n = 2` and `n = 3`
give 0. Mirror images and rotations count separately: the four placements for `n = 6` are all
turns and flips of one pattern.

Since `n` is at most 10, an interviewer isn't asking for a formula (there isn't one). They want
the search, written so that it counts without waste.

## Brute force

The columns are a permutation of `0..n-1`, so try them all and count those with no shared
diagonal:

```python
from itertools import permutations

count = 0
for cols in permutations(range(n)):
    down = {r - c for r, c in enumerate(cols)}  # the diagonals the queens are on
    up = {r + c for r, c in enumerate(cols)}
    count += len(down) == n and len(up) == n
```

That's `n!` permutations: 3.6 million for `n = 10`, about two seconds in Python. Calling the
N-Queens solution and taking `len()` of its result is much faster, but it writes out `n` strings
for every placement only to throw them away.

## The key insight: count instead of collecting

The N-Queens search already prunes: it places one row at a time and abandons a square as soon as
it's attacked, so for `n = 10` it visits 35,539 partial placements instead of 3.6 million
permutations. To count, let the recursion **return a number**: the ways to fill the rows from
`row` down, given the queens above.

```mermaid
flowchart TD
  A["count(row)"] --> B{"row == n?"}
  B -->|yes| C["return 1: a full board"]:::good
  B -->|no| D["total = 0"]
  D --> E["for each safe column:<br/>total += count(row + 1)<br/>with that queen placed"]
  E --> F["return total"]
```

Nothing is collected, so the remaining cost is the bookkeeping at each square: which columns and
diagonals are taken. That's where bitmasks come in.

### Three sets as three integers

With `n <= 10`, a set of columns fits in one integer: bit `c` is 1 when column `c` is taken (see
[bitmasks as sets](#/algo/learn/data-structures/bitmasks-as-sets)). Adding is `|`, testing is
`&`, and one operation combines all three sets:

```python
taken = cols | down | up
free = ~taken & ((1 << n) - 1)  # keep only the n real columns
```

The column mask is easy. The trick is the diagonals. Instead of storing which diagonals are
taken, store **which columns of the current row they hit**. A diagonal going down to the right
hits column `c` in this row and column `c + 1` in the next, so moving down a row shifts the whole
`down` mask one place toward higher columns (`<< 1`). A diagonal going down to the left moves the
other way (`>> 1`). Bits pushed past either edge fall off the board, which is right: those
diagonals leave the board too.

Here is the first placement for `n = 6`, columns 1, 3, 5, 0, 2, 4, at its first three rows. The
masks are drawn with column 0 on the left, so `<< 1` moves every mark one cell to the right:

```grid
_ Q _ _ _ _
_ _ _ Q _ _
_ x x x x _
highlight: 0,1 1,3
caption: queens in rows 0 and 1; row 2 is attacked in columns 1 to 4
```

```array
label: cols
values: 0 1 0 0 0 0
highlight: 1
caption: row 1, after a queen in column 1
---
label: down
values: 0 0 1 0 0 0
highlight: 2
caption: its down-right diagonal reaches column 2 in row 1
---
label: up
values: 1 0 0 0 0 0
highlight: 0
caption: its down-left diagonal reaches column 0
---
label: free
values: 0 0 0 1 1 1
highlight: 3..5
caption: free = not (cols or down or up): columns 3 to 5; the path takes 3
```

```array
label: cols
values: 0 1 0 1 0 0
highlight: 1 3
caption: row 2, after the queen in column 3
---
label: down
values: 0 0 0 1 1 0
highlight: 3 4
caption: (down | bit) << 1: the old diagonal moved to 3, the new one is at 4
---
label: up
values: 0 0 1 0 0 0
highlight: 2
caption: (up | bit) >> 1: the old one fell off the left, the new one is at 2
---
label: free
values: 1 0 0 0 0 1
highlight: 0 5
caption: columns 0 and 5 are safe, as the board above shows
```

### Taking the free columns one at a time

`free & -free` keeps only the lowest set bit (in two's complement, `-free` flips every bit above
it). Clear it with `free ^= bit` and repeat until `free` is 0. Each loop step is one safe column,
with no wasted checks on the attacked ones:

```grid
collabels: 5 4 3 2 1 0
rowlabels: free -free free&-free
1 1 1 0 0 0
0 0 1 0 0 0
0 0 1 0 0 0
highlight: 0,2 1,2 2,2
caption: written as binary, column 0 on the right: the lowest free column is 3
```

## The solution

```solution
```

**Why it's correct.** It's the N-Queens search with different bookkeeping. `cols`, `down` and
`up` mark exactly the squares of the current row attacked by the queens above, so `free` is the
set of safe squares, and each one is tried once. A board with all `n` columns filled (`cols ==
full`) has a queen in every row, none attacked, so it counts 1, and each placement is counted once
because the sequence of choices that builds it is unique.

What to watch for:

- **Mask the complement.** In Python `~taken` is negative, with infinitely many 1 bits, so without
  `& full` the loop never ends. In Java and C++, the bits above `n` would turn into phantom
  columns.
- **Shift after adding the new queen**: `(down | bit) << 1`, not `down << 1 | bit`. The new
  queen's own diagonal needs to move down a row too.
- **Nothing to undo.** The masks are arguments, so each call has its own copies; unlike the set
  version, there's no un-choose step to forget.

## Complexity

- **Time: O(n!)** as a bound, the same search tree as N-Queens: at most `n` choices in row 0, `n -
  1` in row 1, and so on. Each node now costs O(1) word operations. For `n = 10` that's 35,539
  nodes, and the bitmask version runs about four times faster than the one with sets.
- **Space: O(n)** for the recursion: one frame per row, each holding three integers.

## Pitfalls and variations

- **Collecting boards and returning `len()`.** Correct, but it builds `n²` characters for each
  placement just to count it.
- **Stopping at the first placement.** The count needs every placement, so the loop goes on after
  a success; there's no early return.
- **Use the symmetry.** Mirroring a placement left to right gives a different placement, so count
  only those whose first queen is in the left half and double it. For odd `n`, add the count with
  the first queen in the middle column once.
- **Bigger boards.** The count grows quickly (14,200 for `n = 12`, 2,279,184 for `n = 15`)
  and no formula is known. Faster programs combine bitmasks, symmetry and running the first rows'
  branches in parallel.
- **Only one placement.** A valid placement for any `n >= 4` can be written down without
  searching at all, by a known construction.
- **List them all instead** is [N-Queens](#/algo/problem/a211_n_queens). For more bit tricks
  like `x & -x` and `x & (x - 1)`, see [Counting Bits](#/algo/problem/a55_counting_bits) and the
  [bit manipulation](#/algo/learn/data-structures/bit-manipulation) section.
