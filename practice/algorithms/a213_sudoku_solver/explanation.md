## Understand the problem

Every cell belongs to three **units**: its row, its column and its 3 x 3 box. Each unit must end
up holding 1 to 9 exactly once. So the digits a cell can still take are the ones that none of
the other cells in its units already hold. In Example 1, the top-left cell is already pinned
down:

```grid
_ 3 _ _ 5 _ _ _ _
8 9 5 _ 7 _ _ _ _
2 1 _ _ _ 3 _ _ _
_ _ _ _ 2 _ 5 8 3
_ 6 2 _ _ _ 9 _ 1
_ 7 _ _ _ _ _ _ 6
7 _ _ _ 8 _ _ 3 _
6 _ _ _ 9 2 _ _ 7
_ _ 1 _ 6 _ _ 4 8
highlight: 0,0 0,1 0,2 0,3 0,4 0,5 0,6 0,7 0,8 1,0 1,1 1,2 2,0 2,1 2,2 3,0 4,0 5,0 6,0 7,0 8,0
caption: the units of cell (0, 0) hold 1, 2, 3, 5, 6, 7, 8 and 9: it must be 4
```

Most cells aren't that easy: early on, a typical empty cell has two to six digits left, and a
human solver uses chains of deductions. A program doesn't need to be clever. It can guess, check,
and take back guesses that lead nowhere, as long as it rejects bad guesses early.

Points to settle before coding:

- **The method returns nothing.** It writes the digits into `board`, and must leave the givens
  alone.
- **The board may already be full.** Then there's nothing to do.
- **Digits are strings**, `"1"` to `"9"`, and empty cells are `"."`.
- **The puzzles are valid and have one solution**, so the search can stop at the first full
  board it finds.
- **Few givens make it harder.** 17 is the fewest a puzzle with one solution can have, and with
  64 empty cells a careless search can take a very long time.

## Brute force

Fill every empty cell with every digit and check the rules once the board is full. With `k` empty
cells that's `9^k` boards: Example 1 has 51 empty cells, so about 5 × 10^48. It never finishes.

The waste is plain: if the first two cells already hold the same digit in one row, nothing
written in the other 49 cells can fix it, yet the brute force tries every one of those boards.

## The key insight: check each digit as it goes in

Fill one empty cell at a time, and only with digits that don't clash with its row, column or box.
Then recurse to fill the rest. If the recursion comes back empty-handed, erase the digit and try
the next. If no digit fits the cell, return `False`: some earlier choice was wrong, and the caller
moves on to *its* next digit. This is [backtracking](#/algo/learn/patterns/backtracking): choose,
explore, un-choose.

```mermaid
flowchart TD
  S["solve()"] --> F{"any empty cell left?"}
  F -->|no| T["return True:<br/>the board is full"]:::good
  F -->|yes| P["pick an empty cell"]
  P --> D{"another digit that fits<br/>its row, column and box?"}
  D -->|no| X["erase the cell,<br/>return False"]:::bad
  D -->|yes| W["write it, mark it used"]
  W --> R{"solve()"}
  R -->|True| T2["return True"]:::good
  R -->|False| U["unmark it"]
  U --> D
```

### Checking a digit in O(1)

Scanning the row, the column and the box for each candidate digit is 27 reads. Instead, keep the
digits used in each unit in a [set](#/algo/learn/data-structures/hash-maps-and-sets): `rows[r]`,
`cols[c]` and `boxes[b]`, filled from the givens at the start. A digit fits when it's in none of
the three. Writing a digit adds it to the three sets, and erasing it removes it again.

The boxes are numbered left to right, top to bottom, and `(r // 3) * 3 + c // 3` gives a cell's
box: `r // 3` is its band of three rows and `c // 3` its stack of three columns.

```grid
rowlabels: 0 1 2 3 4 5 6 7 8
collabels: 0 1 2 3 4 5 6 7 8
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
caption: cell (4, 7): (4 // 3) * 3 + 7 // 3 = 3 + 2 = box 5
```

With the sets, the search that fills cells in reading order solves typical puzzles in a few
milliseconds and is the answer most interviewers expect.

### Which cell next? The one with the fewest options

Reading order has a weak spot: it may spend a long time guessing in a cell with six options while
a cell further down has only one, or none. A cell with **one** option is forced, so filling it
costs no guess. A cell with **none** proves that an earlier guess was wrong, and finding it now,
rather than forty cells later, cuts off everything that would have been built on that guess.

So at every step, fill the most constrained cell: the one with the fewest digits left. Here are
the counts for Example 1 at the start (givens left blank):

```grid
1 _ 3 6 _ 5 6 5 3
_ _ _ 4 _ 3 5 3 2
_ _ 3 4 1 _ 4 4 3
3 1 2 5 _ 5 _ _ _
3 _ _ 5 2 4 _ 1 _
5 _ 4 6 3 5 2 1 _
_ 3 2 3 _ 3 3 _ 3
_ 3 3 4 _ _ 1 2 _
3 2 _ 3 _ 2 1 _ _
highlight: 0,0 2,4 3,1 4,7 5,7 7,6 8,6
caption: digits left per empty cell: the cells with 1 are forced
```

The search takes `(0, 0)` first and writes its 4, which in turn narrows the cells around it. On
this puzzle every step turns out to be forced: the search fills all 51 cells without a single
wrong guess, where reading order makes 1,228 calls.

The difference grows with the difficulty. On one 17-given puzzle, reading order makes 26.6
million calls (about 15 seconds in Python), while choosing the fewest options first makes 12,457
(about 0.1 seconds).

## The solution

```solution
```

**Why it's correct.** A digit is written only if it's not yet in the cell's row, column or box,
so the board never breaks a rule, and a full board is a solution. Every digit that fits is tried
in every cell the search picks, and a digit that doesn't fit can't be part of any solution, so if
a solution exists the search reaches it. Choosing a different cell order changes how fast that
happens, not whether it does.

Details that matter:

- **Return `True` straight up the chain.** Once the board is full, every caller must stop. A
  search that keeps looping after a success undoes its own digits on the way back and leaves the
  board as it found it.
- **Undo everything a choice did**: the digit in the three sets, the cell back to `"."`, and the
  cell back in `empty`.
- **A cell with no options** makes the loop body run zero times, so `solve()` returns `False` at
  once. That is the early dead end the cell order is designed to find.
- **Removing from `empty`** swaps the chosen cell with the last one and pops, which is O(1). The
  order of `empty` doesn't matter, because the next step scans all of it anyway.
- The Java and C++ versions keep each set as a 9-bit mask (bit `d` for digit `d`), which turns
  the options of a cell into `~(rows[r] | cols[c] | boxes[b])` and the count into a popcount. See
  [bitmasks as sets](#/algo/learn/data-structures/bitmasks-as-sets).

## Complexity

With `k` empty cells:

- **Time: O(9^k)** in the worst case, like any backtracking over `k` choices with up to nine
  options each. That bound is far from what happens: the checks and the cell order keep real
  searches to tens or thousands of calls. Each call scans the empty cells to pick the next one,
  O(k) set operations, which is why reading order can be faster on puzzles it happens to suit:
  on the 17-given puzzle in the tests it makes 3,791 cheap calls, against 2,364 dearer ones.
  Its worst cases are what you're guarding against.
- **Space: O(k)** for the recursion, one level per filled cell, plus the 27 sets of at most nine
  digits.

Since the board is always 9 x 9, you could call everything O(1). Say so if asked, but the useful
answer is the size of the search and what shrinks it.

## Pitfalls and variations

- **`range(1, 9)`** stops at 8. Any puzzle that needs a 9 fails; one of the tests has every 9
  missing.
- **The box index.** `r // 3 + c // 3` only goes from 0 to 4, so different boxes share a set.
- **Forgetting to erase.** A solution that checks digits by reading the board, rather than
  sets, must put `"."` back after a dead end, or the leftover digit blocks valid choices for the
  cells around it.
- **Validate Sudoku** (is a partly filled board breaking a rule?) is just the setup loop here:
  return `False` when a given is already in its row's, column's or box's set.
- **Is the solution unique?** Count solutions instead of stopping at the first, and stop counting
  at two. Puzzle setters remove givens one by one while the count stays at one, which is how
  most of the puzzles in these tests were made.
- **Constraint propagation.** Strong solvers keep each cell's options and, after every
  placement, fill in forced cells and any digit that has only one possible place in a unit,
  before guessing. That solves most puzzles with no guessing at all.
- **Exact cover.** Sudoku is an exact cover problem (each cell, and each digit in each unit,
  covered exactly once), which Knuth's Dancing Links solves very fast. Mention it; nobody expects
  it written in an interview.
- The same choose, check, undo search places queens in
  [N-Queens](#/algo/problem/a211_n_queens) and walks a grid in
  [Word Search](#/algo/problem/a48_word_search).
