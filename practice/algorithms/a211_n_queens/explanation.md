## Understand the problem

A queen attacks along four lines: its row, its column and its two diagonals. We need every way to
put `n` queens on the board with no two on a shared line, written out as boards of strings.

The first thing to notice is that **each row holds exactly one queen**. Two in one row attack each
other, and `n` queens can't fit in `n` rows otherwise. The same goes for columns. So a placement is
really a list of `n` column numbers, one per row, all different, with a diagonal condition on
top. The board `["..Q.", "Q...", "...Q", ".Q.."]` is the list `[2, 0, 3, 1]`.

The number of placements jumps around as `n` grows, and three sizes have none:

| `n` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| placements | 1 | 0 | 0 | 2 | 10 | 4 | 40 | 92 | 352 |

Edge cases: `n = 1` returns `[["Q"]]` (one queen on one square is a valid placement), and `n = 2`
and `n = 3` return `[]`. Six has fewer placements than five, so don't expect a pattern.

## Brute force

The plainest search puts a queen anywhere in each row, `n^n` arrangements, and checks each one
when it is complete. That's 16.8 million boards for `n = 8` and 387 million for `n = 9`.

Using "one per column" as well cuts this to the permutations of the columns: `n!` lists, 362,880
for `n = 9`. Only the diagonals are left to check:

```python
from itertools import permutations

boards = []
for cols in permutations(range(n)):  # one queen per row and per column
    down = {r - c for r, c in enumerate(cols)}  # the diagonals the queens are on
    up = {r + c for r, c in enumerate(cols)}
    if len(down) == n and len(up) == n:  # no two queens share a diagonal
        boards.append(["." * c + "Q" + "." * (n - c - 1) for c in cols])
```

At `n = 9` this takes about 0.2 s in Python, so it would pass here. But it's the brute force: it
builds every complete arrangement before it looks at any of them, and `n!` grows fast (479 million
at `n = 12`). An interviewer will ask you to do better.

## The key insight: reject a queen as soon as it's attacked

Build the placement row by row, and check each new queen against the queens above it *before*
moving on. If the queen in row 2 is attacked, no choice for rows 3 to `n - 1` can fix that, so the
whole subtree of placements that start that way is skipped at once. With `n = 8`, one conflict in
row 1 removes the 720 permutations that would have filled the six rows below it. This is
[backtracking](#/algo/learn/patterns/backtracking) with pruning: choose, check, explore, undo.

Here is the search for `n = 4`, columns tried left to right. `x` marks the squares in the rows
below that the queens already attack:

```grid
Q _ _ _
x x _ _
x _ x _
x _ _ x
highlight: 0,0
caption: a queen at (0, 0): row 1 has two free squares
---
Q _ _ _
_ _ Q _
x x x x
x _ x x
highlight: 0,0 1,2
caption: (1, 2) attacks the rest of row 2: dead end, undo it
---
Q _ _ _
_ _ _ Q
_ Q _ _
x x x x
highlight: 0,0 1,3 2,1
caption: (1, 3), then (2, 1), and row 3 is all attacked: undo back to row 0
---
_ Q _ _
_ _ _ Q
Q _ _ _
_ _ Q _
highlight: 0,1 1,3 2,0 3,2
caption: starting at (0, 1) gets through every row: a placement
```

The whole search is a tree of partial placements, each node the list of columns chosen so far.
Most branches die after a row or two:

```mermaid
flowchart TD
  R["[ ]"] --> A["[0]"]
  R --> B["[1]"]
  R --> C["[2]"]:::muted
  R --> D["[3]"]:::muted
  A --> A2["[0, 2]"]:::bad
  A --> A3["[0, 3]"]
  A3 --> A31["[0, 3, 1]"]:::bad
  B --> B3["[1, 3]"]
  B3 --> B30["[1, 3, 0]"]
  B30 --> B302["[1, 3, 0, 2]"]:::good
```

Red nodes are dead ends, green is a placement, and the grey subtrees are mirror images of the two
drawn. For `n = 8`, the search visits 2,057 partial placements (counting the empty board and the
92 complete ones) instead of 40,320 permutations or 16.8 million arrangements.

### Checking a square in O(1)

Comparing a new square with every queen above it costs O(n). Instead, give every line a number,
and keep a set of the lines already taken. Columns are numbered already. For the diagonals:

```grid
rowlabels: 0 1 2 3
collabels: 0 1 2 3
0 -1 -2 -3
1 0 -1 -2
2 1 0 -1
3 2 1 0
highlight: 0,1 1,2 2,3
caption: row - col is the same all along a diagonal going down to the right
---
rowlabels: 0 1 2 3
collabels: 0 1 2 3
0 1 2 3
1 2 3 4
2 3 4 5
3 4 5 6
highlight: 0,3 1,2 2,1 3,0
caption: row + col is the same all along a diagonal going down to the left
```

So a square `(row, col)` is safe exactly when `col`, `row - col` and `row + col` are all unused:
three set lookups. Placing a queen adds the three numbers, and undoing it removes them.

## The solution

```solution
```

**Why it's correct.** Each level of the recursion places the queen of one row, so no two queens
share a row. The three sets reject any square whose column or diagonal is taken, so every board
that reaches `row == n` is valid. And every valid placement is found: the loop tries every column
in every row, and it skips only attacked squares, which no valid placement uses. Each placement
is recorded once, because the list of column choices that leads to it is unique.

Details that matter:

- **Undo all four things**: the column, both diagonals and the entry in `queens`. Forgetting one
  leaves a line blocked for the rest of the search, and placements go missing without an error.
- **Build the strings only at the end.** The search works with column numbers; turning `queens`
  into strings happens once per placement, not at every step.
- **`row - col` can be negative.** That's fine in a set. With boolean arrays instead (as the Java
  and C++ versions use), shift it by `n - 1` so it runs from 0 to `2n - 2`.

## Complexity

- **Time: O(n!)** as a bound. Row 0 has at most `n` choices, row 1 at most `n - 1` free columns,
  and so on, and each placement found costs O(n²) to write out. Pruning makes the real search far
  smaller: 8,394 nodes for `n = 9` against 9! = 362,880.
- **Space: O(n)** for the recursion, the sets and `queens`, not counting the output. The output
  itself holds `S(n)` boards of `n²` characters, where `S(n)` is the number of placements.

## Pitfalls and variations

- **Checking only the column.** Diagonals are the hard part; test with `n = 4`, where the column
  check alone accepts all 24 permutations.
- **One diagonal direction only.** `abs(r1 - r2) == abs(c1 - c2)` covers both, and so do the two
  sets. Using only `row - col` accepts queens that touch corner to corner going the other way.
- **Copying a mutable board.** If you keep a `list[list[str]]` board and change it in place, record
  `["".join(row) for row in board]`, not the board itself, or every recorded board ends up blank.
- **Symmetry.** Every placement's mirror image is also a placement. Search only first-row columns
  in the left half and add each board's mirror, which halves the work. Take care with the middle
  column when `n` is odd: its boards must not be mirrored a second time.
- **Only the count.** [N-Queens II](#/algo/problem/a212_n_queens_ii) asks how many placements
  there are, which removes the boards and invites bitmasks for the three sets.
- **One placement for a huge `n`.** Backtracking is too slow at `n = 1,000`, but a valid
  placement can be written down directly for every `n >= 4` by a known construction, or found by
  repair heuristics that move the most-attacked queen.
- **Other boards.** [Sudoku Solver](#/algo/problem/a213_sudoku_solver) is the same choose,
  check, undo search, with a digit per cell instead of a queen per row, and
  [Word Search](#/algo/problem/a48_word_search) marks and unmarks cells of a grid the same way.
