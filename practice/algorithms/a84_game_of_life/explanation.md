## Understand the problem

For each cell, count its live neighbours, then apply the rules:

| Now | Live neighbours | Next |
|---|---|---|
| live | 0 or 1 | dead (loneliness) |
| live | 2 or 3 | live |
| live | 4 to 8 | dead (overcrowding) |
| dead | exactly 3 | live (birth) |
| dead | anything else | dead |

So a cell is live next time when it has exactly 3 live neighbours, or when it is live now and has
exactly 2. That one line replaces the table.

The counts for Example 2, where the edges and corners have fewer than eight neighbours:

```grid
collabels: 0 1 2 3
rowlabels: 0 1 2
3 3 3 2
3 5 7 3
3 3 4 2
highlight: 0,0 1,1 2,3
caption: live neighbours of each cell in Example 2
```

`(0, 0)` is dead with 3, so it is born. `(1, 1)` is live with 5 and dies. `(2, 3)` is live with 2
and survives. Edge cases: a 1 x 1 board (a single live cell has no neighbours and dies), a single
row or column, and the board's edges, where the 3 x 3 block around a cell must be clipped.

## Brute force: a copy of the board

The catch is the phrase "at the same moment". Update cells one by one, in place, and a cell read
later as a neighbour already shows its *new* state. On Example 1, reading row by row:

```grid
0 1 0
1 1 1
0 0 0
highlight: 0,1
caption: (0, 1) has 3 live neighbours: born. Correct so far
---
0 1 1
1 1 1
0 0 0
highlight: 0,2
caption: (0, 2) now counts the new (0, 1): 3 neighbours, born. Wrong
```

The cure is to compute the next generation from an untouched copy:

```python
old = [row[:] for row in board]  # read from old, write into board
for r in range(rows):
    for c in range(cols):
        live = count_live_neighbours(old, r, c)
        board[r][c] = int(live == 3 or (old[r][c] == 1 and live == 2))
```

That is correct and **O(m · n)** time: each cell looks at at most 8 neighbours. It also uses
**O(m · n) extra space** for the copy, which is what the follow-up asks you to remove.

## The key insight: keep both generations in each cell

A cell's state is 0 or 1, one bit, and a Python integer has plenty of room. Store the current
state in bit 0 and write the next state into bit 1. A cell then holds one of four values:

| Value | Bits | Means |
|---|---|---|
| 0 | `00` | dead now, dead next |
| 1 | `01` | live now, dead next |
| 2 | `10` | dead now, live next |
| 3 | `11` | live now, live next |

Neighbour counts read `cell & 1`, the current state, whatever has been written into bit 1. So the
first pass can update cells in any order without disturbing the counts of the cells after them.
A second pass shifts every cell right by one bit (`cell >>= 1`), which drops the old state and
leaves the new one. This is the [bit manipulation](#/algo/learn/data-structures/bit-manipulation)
idea of packing several small values into one integer.

Example 1 again:

```grid
0 0 0
1 1 1
0 0 0
caption: start: every cell is 0 or 1 (bit 0)
---
0 2 0
1 3 1
0 2 0
highlight: 0,1 1,1 2,1
caption: after pass 1: births become 2, the survivor 3, the dying ends stay 1
---
0 1 0
0 1 0
0 1 0
highlight: 0,1 1,1 2,1
caption: after pass 2 (>> 1): bit 1 is the new state
```

When pass 1 reaches `(0, 2)`, its neighbour `(0, 1)` already holds 2, but `2 & 1` is 0: still
dead in the current generation, so the count stays right.

## The solution

```solution
```

Why it works: during the first pass bit 0 of every cell is never written (`|= 2` only touches bit
1), so every count sees exactly the current generation, as if the board had been copied. Cells
that die are never written at all: their bit 1 is already 0. The shift then moves each cell's next
state into place.

Things to watch:

- **Subtract the cell itself.** Looping over the full 3 x 3 block counts the cell too; take its
  own `& 1` off (or skip `(0, 0)`).
- **Clip to the board.** `max(r - 1, 0)` and `min(r + 2, rows)` keep the block on the board. In
  Python a negative index wraps round to the other side instead of failing, which silently counts
  the wrong cells.
- **Always mask.** Reading `board[nr][nc]` without `& 1` counts a 2 or 3 as live or doubles it.

## Complexity

- **Time: O(m · n).** Each cell reads at most 9 cells in the first pass and is shifted once in
  the second.
- **Space: O(1) extra.** Both generations live in the board itself.

Every approach is O(m · n) time, since each cell must be looked at, so the tests can't tell the
copy from the in-place version: they check correctness only. The interviewer is asking about
space, and expects the encoding (or an equivalent one) once they say "no copy".

## Pitfalls and variations

- **Updating in place without encoding** gives wrong answers on almost every board (Example 1
  above).
- **Other encodings work too.** A common one uses -1 for "live now, dead next" and 2 for "dead
  now, live next", and counts a neighbour as live when its value is 1 or -1. The bit version needs
  no special cases in the count.
- **An infinite board.** You can't store an infinite grid, so store the live cells as a set of
  `(r, c)` pairs. Count neighbours with a hash map: each live cell adds 1 to its eight neighbours'
  counts. Then apply the rules to every cell that got a count. The work is proportional to the
  number of live cells, not the board's area. See [hashing](#/algo/learn/patterns/hashing).
- **A board too big for memory**, read a row at a time: each new row depends only on the rows
  above and below it, so three rows in memory are enough.
- **Many generations.** Run the update in a loop. Patterns like Example 1 (a period-2 oscillator)
  repeat, and detecting a repeat means hashing whole boards.
- **The neighbour loop** is the same eight-direction scan used in other grid problems, such as
  counting islands with diagonal connections; see [grids](#/algo/learn/data-structures/grids).
