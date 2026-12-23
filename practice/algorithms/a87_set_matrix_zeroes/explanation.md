## Understand the problem

Each zero that is in the matrix at the start wipes out its row and its column. The result depends
only on **which rows and which columns contain a zero**: a cell ends up 0 exactly when its row or
its column had one.

The trap is the order of work. Clear rows and columns as soon as a zero turns up, and the scan
later meets the zeros it just wrote and treats them as original. On Example 1:

```grid
3 0 1 6
0 0 0 0
9 0 7 3
highlight: 1,1
caption: the zero at (1, 1) clears row 1 and column 1 straight away ...
---
3 0 0 6
0 0 0 0
9 0 0 3
highlight: 1,2
caption: ... then the scan reaches (1, 2), now 0, and clears column 2 too
```

Keep going and column 3 and row 2 fall the same way. Only the 3 in the top-left corner survives,
where six values should have. So the job has two phases: **find** the rows and columns to clear,
**then** clear them.

Edge cases: no zeros (nothing changes), all zeros, a single row or column, and zeros in the first
row or column, which matter for the O(1) solution below.

## Brute force: a copy, then sets

The simplest correct version reads from a copy and clears in the original: O(m · n) time and
**O(m · n) extra space**.

The copy holds far more than needed. All that matters is the set of rows with a zero and the set
of columns with a zero:

```python
zero_rows, zero_cols = set(), set()
for r in range(rows):
    for c in range(cols):
        if matrix[r][c] == 0:
            zero_rows.add(r)
            zero_cols.add(c)
for r in range(rows):
    for c in range(cols):
        if r in zero_rows or c in zero_cols:
            matrix[r][c] = 0
```

**O(m · n) time and O(m + n) extra space**, a good first answer. The follow-up is: can you do it
in O(1)?

## The key insight: keep the notes inside the matrix

The two sets are really two lists of flags: one per row (m flags) and one per column (n flags).
The matrix already has a row of n cells and a column of m cells: **row 0 and column 0**. Use them
as the notebooks. Write a 0 into `matrix[0][c]` to mean "clear column c", and into `matrix[r][0]`
to mean "clear row r".

Overwriting those cells loses nothing that matters. A notebook cell is only set to 0 when its row
or column will be cleared anyway, and then its old value would have become 0 regardless.

Example 2, step by step:

```grid
5 2 8 1
9 0 3 4
6 7 1 0
highlight: 1,1 2,3
caption: start: zeros at (1, 1) and (2, 3)
---
5 0 8 0
0 0 3 4
0 7 1 0
highlight: 0,1 0,3 1,0 2,0
caption: pass 1: mark rows 1 and 2 in column 0, columns 1 and 3 in row 0
---
5 0 8 0
0 0 0 0
0 0 0 0
highlight: 1,1 1,2 1,3 2,1 2,2 2,3
caption: pass 2: clear each inner cell whose row or column is marked
```

Last come the notebooks themselves. Here the corner is 5, so row 0 had no zero and stays (its
two zeros are column marks, which are correct as they are), and column 0 had no zero of its own.

### The corner problem

`matrix[0][0]` is in both notebooks. It can't say both "row 0 had a zero" and "column 0 had a
zero", so give it one job. Let the corner stand for row 0, and check column 0 with a boolean,
`first_col_has_zero`, **before** pass 1 writes any marks into it.

Order matters at the end too. The notebooks are read in pass 2, so clear the inner cells first,
then row 0 (if the corner is 0), then column 0 (if the flag is set). In Example 3 both are needed:
the 0 at `(0, 2)` makes the corner 0, so row 0 is cleared, and the 0 at `(2, 0)` set the flag, so
column 0 is cleared.

## The solution

```solution
```

Why it is correct: after pass 1, `matrix[r][0]` is 0 exactly when row `r` had a zero (for any
row), and `matrix[0][c]` is 0 exactly when column `c` had one (for `c >= 1`). Pass 1 never
mistakes a mark for an original zero: it writes into column 0, which it never reads, and into
row 0, which it has finished reading before it marks anything from a later row. Pass 2 then gives
every inner cell its final value, and the last two steps finish row 0 and column 0 from the
corner and the flag.

## Complexity

- **Time: O(m · n).** Two passes over the matrix, plus one over the first row and the first
  column.
- **Space: O(1) extra.** One boolean. The notes live in cells that were going to be overwritten.

Every version is O(m · n) time, so the tests can't separate them by speed and check correctness
only. The interviewer is grading the space: O(m · n), then O(m + n), then O(1) is the usual
progression, and stating each step's cost out loud is part of the answer. See
[space complexity](#/algo/learn/complexity/space-complexity).

## Pitfalls and variations

- **Clearing during the scan** (the cascade above) turns far too much into zeros.
- **Clearing row 0 or column 0 before pass 2** erases the marks the inner cells need.
- **Letting the corner mean both** clears column 0 whenever row 0 had a zero, or the reverse.
  Tests with a single zero in the top row, or a single zero in the left column, catch this.
- **Marking with a special value** such as -1 or `float("inf")` instead of 0. Any integer from
  -10^9 to 10^9 can appear in the input, so an integer marker can collide with real data, and a
  non-integer one breaks in Java and C++. Writing 0 into cells that will become 0 anyway is safe
  by construction.
- **Only the original zeros count.** If the question changes so that new zeros also spread, the
  answer is all zeros as soon as there is a single zero, which is worth saying if asked.
- **Game of Life** stores two generations in each cell for the same reason: to avoid a copy of
  the board. See [Game of Life](#/algo/problem/a84_game_of_life).
