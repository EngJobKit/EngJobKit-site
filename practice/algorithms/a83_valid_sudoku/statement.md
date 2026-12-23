A Sudoku board is a 9 x 9 grid of cells, divided into nine 3 x 3 boxes. `board[r][c]` is the
cell in row `r` and column `c`: a digit from `"1"` to `"9"`, or `"."` if the cell is empty.

Check whether the digits already on the board break any of the three Sudoku rules:

- a digit may appear at most once in each row,
- at most once in each column,
- and at most once in each of the nine 3 x 3 boxes.

Return `True` if no rule is broken and `False` otherwise. Only the filled cells are checked: the
board doesn't have to be solvable, and empty cells never cause a problem.

**Example 1**

```
Input:  board = [[".", "9", "6", ".", ".", ".", ".", "7", "."],
                 [".", ".", ".", ".", ".", ".", ".", "6", "9"],
                 [".", ".", ".", ".", ".", "8", "2", ".", "."],
                 ["6", ".", "3", "2", ".", ".", ".", ".", "5"],
                 [".", "2", ".", "5", "4", "7", "6", ".", "."],
                 [".", ".", "4", ".", ".", ".", ".", "9", "."],
                 [".", ".", "8", "7", "2", ".", ".", "5", "."],
                 [".", ".", "2", ".", ".", ".", ".", "8", "."],
                 [".", ".", "5", ".", "8", ".", ".", ".", "."]]
Output: True
```

Every row, column and box holds each of its digits once.

**Example 2**

```
Input:  board = [[".", "9", "6", ".", ".", ".", ".", "7", "."],
                 [".", ".", ".", ".", ".", ".", ".", "6", "9"],
                 [".", "6", ".", ".", ".", "8", "2", ".", "."],
                 ["6", ".", "3", "2", ".", ".", ".", ".", "5"],
                 [".", "2", ".", "5", "4", "7", "6", ".", "."],
                 [".", ".", "4", ".", ".", ".", ".", "9", "."],
                 [".", ".", "8", "7", "2", ".", ".", "5", "."],
                 [".", ".", "2", ".", ".", ".", ".", "8", "."],
                 [".", ".", "5", ".", "8", ".", ".", ".", "."]]
Output: False
```

The same board with a 6 added at row 2, column 1. Row 2 and column 1 have no other 6, but the
top-left box already has one at row 0, column 2.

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
highlight: 0,2 2,1
dim: 0,3 0,4 0,5 1,3 1,4 1,5 2,3 2,4 2,5 3,0 3,1 3,2 4,0 4,1 4,2 5,0 5,1 5,2 3,6 3,7 3,8 4,6 4,7 4,8 5,6 5,7 5,8 6,3 6,4 6,5 7,3 7,4 7,5 8,3 8,4 8,5
caption: two 6s in the top-left box (boxes alternate shading)
```

**Example 3**

```
Input:  board = [[".", "9", "6", ".", ".", ".", ".", "7", "."],
                 [".", ".", ".", ".", "4", ".", ".", "6", "9"],
                 [".", ".", ".", ".", ".", "8", "2", ".", "."],
                 ["6", ".", "3", "2", ".", ".", ".", ".", "5"],
                 [".", "2", ".", "5", "4", "7", "6", ".", "."],
                 [".", ".", "4", ".", ".", ".", ".", "9", "."],
                 [".", ".", "8", "7", "2", ".", ".", "5", "."],
                 [".", ".", "2", ".", ".", ".", ".", "8", "."],
                 [".", ".", "5", ".", "8", ".", ".", ".", "."]]
Output: False
```

This time a 4 is added at row 1, column 4. It fits its row and its box, but column 4 already has
a 4 in row 4.

**Constraints**

- `board` has exactly 9 rows, each of exactly 9 cells.
- Every cell is a single character: a digit from `"1"` to `"9"`, or `"."`.
