You are given an `m x n` board where every cell holds `"X"` or `"O"`. A **region** is a group of
`"O"` cells joined edge to edge (up, down, left or right; corners don't join).

A region is **surrounded** if none of its cells is on the border of the board: it is completely
enclosed by `"X"` cells. **Capture** every surrounded region by turning all its cells into
`"X"`. Regions with at least one cell on the border stay as they are.

Change `board` in place: the method returns nothing, and the tests compare `board` after the
call.

**Example 1**

```
Input:  board = [["X", "X", "X", "X", "X"],
                 ["X", "O", "O", "X", "X"],
                 ["X", "X", "O", "X", "O"],
                 ["X", "O", "X", "X", "O"],
                 ["X", "X", "X", "O", "X"]]
Output:         [["X", "X", "X", "X", "X"],
                 ["X", "X", "X", "X", "X"],
                 ["X", "X", "X", "X", "O"],
                 ["X", "X", "X", "X", "O"],
                 ["X", "X", "X", "O", "X"]]
```

The three cells in the upper middle and the single cell at `(3, 1)` are enclosed, so they are
captured. The pair on the right edge and the cell on the bottom edge touch the border and stay.

```grid
X X X X X
X O O X X
X X O X O
X O X X O
X X X O X
highlight: 2,4 3,4 4,3
dim: 1,1 1,2 2,2 3,1
caption: highlighted regions touch the border and stay; dimmed ones are captured
```

**Example 2**

```
Input:  board = [["X", "X", "X", "X", "X"],
                 ["X", "O", "X", "O", "X"],
                 ["X", "O", "X", "O", "X"],
                 ["X", "O", "O", "O", "X"],
                 ["X", "X", "X", "O", "X"]]
Output:         [["X", "X", "X", "X", "X"],
                 ["X", "O", "X", "O", "X"],
                 ["X", "O", "X", "O", "X"],
                 ["X", "O", "O", "O", "X"],
                 ["X", "X", "X", "O", "X"]]
```

Nothing changes. The `"O"` cells form one U-shaped region, and its tail reaches the bottom edge
at `(4, 3)`. One border cell is enough to save the whole region, however far inside the rest of
it is.

**Example 3**

```
Input:  board = [["O", "X", "X"],
                 ["X", "O", "X"],
                 ["X", "X", "X"]]
Output:         [["O", "X", "X"],
                 ["X", "X", "X"],
                 ["X", "X", "X"]]
```

The middle cell touches the corner `"O"` only diagonally, so it is a region of its own, and it is
surrounded.

**Constraints**

- `m == board.length` and `n == board[i].length`
- `1 <= m, n <= 100`
- Every `board[i][j]` is `"X"` or `"O"`.
