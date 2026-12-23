## Understand the problem

A filled cell takes part in three checks: its row, its column and its 3 x 3 box. The board is
valid when none of the 27 groups (9 rows, 9 columns, 9 boxes) holds the same digit twice.

Things to settle before coding:

- **Valid isn't solvable.** A board can follow every rule and still have no completion (row 0
  holding 1 to 8, with a 9 already in the column of its empty cell). The question only asks about
  the digits that are there.
- **Empty cells are ignored.** The empty board is valid, and so is a board with one digit.
- **A clash can hide in one group only.** In Example 2 the second 6 is alone in its row and its
  column; only its box gives it away. A solution that checks rows and columns but gets the boxes
  wrong passes many tests and fails that one.

## Brute force: check each group on its own

List the 27 groups as lists of cells, and for each one collect its digits and test for a
repeat (compare `len(digits)` with `len(set(digits))`, or compare every pair):

```python
groups = [[(r, c) for c in range(9)] for r in range(9)]  # rows
groups += [[(r, c) for r in range(9)] for c in range(9)]  # columns
groups += [
    [(top + i, left + j) for i in range(3) for j in range(3)]
    for top in (0, 3, 6)
    for left in (0, 3, 6)
]  # boxes
for group in groups:
    digits = [board[r][c] for r, c in group if board[r][c] != "."]
    if len(digits) != len(set(digits)):
        return False
return True
```

That is correct, and on a fixed 9 x 9 board it is fast: 27 groups of 9 cells, so every cell is
read three times. Comparing every pair within a group instead costs 36 comparisons per group.
Interviewers often generalize to an n x n board (n = 9 here, with √n x √n boxes): the pairwise
version is then O(n³) and the set version O(n²) time, reading each cell three times.

## The key insight: one pass, three sets per cell

Every cell belongs to **exactly one** row, one column and one box, so the three checks can happen
together, as the cell is read. Keep 27 sets, one per group, holding the digits seen so far in it.
For each filled cell, ask its three sets whether they already hold its digit: if any does, that is
a repeat; if not, add the digit to all three. Membership tests in a
[set](#/algo/learn/patterns/hashing) are O(1).

The only puzzle is which box a cell is in. Number the boxes 0 to 8, left to right and top to
bottom. `r // 3` says which band of three boxes the row is in, and `c // 3` which box within the
band, so the box is `(r // 3) * 3 + c // 3`:

```grid
collabels: 0 1 2 3 4 5 6 7 8
rowlabels: 0 1 2 3 4 5 6 7 8
0 0 0 1 1 1 2 2 2
0 0 0 1 1 1 2 2 2
0 0 0 1 1 1 2 2 2
3 3 3 4 4 4 5 5 5
3 3 3 4 4 4 5 5 5
3 3 3 4 4 4 5 5 5
6 6 6 7 7 7 8 8 8
6 6 6 7 7 7 8 8 8
6 6 6 7 7 7 8 8 8
highlight: 4,7
caption: (4, 7) is in box (4 // 3) * 3 + 7 // 3 = 3 + 2 = 5
```

Here is the scan on Example 2, which reads row by row. The 6 at `(0, 2)` goes into the sets for
row 0, column 2 and box 0. When the scan reaches the 6 at `(2, 1)`, row 2's set and column 1's
set have no 6, but box 0's does:

```grid
collabels: 0 1 2 3 4 5 6 7 8
rowlabels: 0 1 2 3 4 5 6 7 8
_ 9 6 _ _ _ _ 7 _
_ _ _ _ _ _ _ 6 9
_ 6 _ _ _ 8 2 _ _
6 _ 3 2 _ _ _ _ 5
_ 2 _ 5 4 7 6 _ _
_ _ 4 _ _ _ _ 9 _
_ _ 8 7 2 _ _ 5 _
_ _ 2 _ _ _ _ 8 _
_ _ 5 _ 8 _ _ _ _
highlight: 0,1 0,2 2,1
dim: 2,5 2,6 3,0 3,2 3,3 3,8 4,1 4,3 4,4 4,5 4,6 5,2 5,7 6,2 6,3 6,4 6,7 7,2 7,7 8,2 8,4
caption: at (2, 1): box 0 already holds {9, 6}, so return False
```

The dimmed digits haven't been read yet. The 7, 6 and 9 at the right of rows 0 and 1 have been,
but they went into box 2's set, not box 0's. The scan stops at the first repeat, so the dimmed
cells are never read.

## The solution

```solution
```

Why it is correct: a digit is rejected exactly when an earlier cell in the same row, column or
box held it, which is the definition of a broken rule. If the loop finishes, every filled cell was
the first of its digit in all three of its groups, so no group has a repeat.

Things to watch:

- **Skip the dots** before anything else. Adding `"."` to the sets would report two empty cells
  in a row as a clash.
- **Check all three sets before adding.** Adding first and checking after would find the digit
  you just added.
- **The box formula.** `r // 3 + c // 3` looks plausible but sends boxes 2, 4 and 6 all to index
  2, so a 6 in each of them is reported as a clash.
- The Java and C++ versions use a `boolean[9][10]` per kind of group instead of sets: with only
  nine possible digits, an array indexed by the digit is a smaller, faster set.

## Complexity

- **Time: O(1)** for the fixed 9 x 9 board: 81 cells, each with three O(1) lookups. For a general
  n x n board it is **O(n²)**, one visit per cell.
- **Space: O(1)** here: at most 81 entries spread over 27 sets. O(n²) for an n x n board.

The board size is fixed, so the tests can't tell the one-pass version from the brute force by
time; they check correctness only. The interviewer still expects the single pass and the box
formula, and usually asks how it scales to n x n.

## Pitfalls and variations

- **Confusing valid with solvable.** Don't try to solve the board; a valid board may have no
  solution, and solving is a much bigger job.
- **Converting `"."` to a number.** `int(".")` raises; compare with `"."` first.
- **One set of keys instead of 27 sets.** Some write a single set of strings like
  `"6 in row 2"`, `"6 in col 1"` and `"6 in box 0"`. It works and reads well; the tuples or
  strings cost a little more than indexing into lists.
- **Bitmasks.** Each group's seen digits fit in 9 bits: test with `mask & (1 << d)` and add with
  `mask |= 1 << d`. Three arrays of 9 integers replace the 27 sets. See
  [bit manipulation](#/algo/learn/data-structures/bit-manipulation).
- **Follow-up: Sudoku Solver.** Filling in the board is a [backtracking](#/algo/learn/patterns/backtracking)
  search: try each digit the three groups allow in the next empty cell, recurse, undo on failure.
  The same three sets (or masks) make each "is this digit allowed?" check O(1).
- **Validating a finished board** is the same code. Each group must then hold all nine digits,
  which, with no repeats and nine cells, it does automatically.
