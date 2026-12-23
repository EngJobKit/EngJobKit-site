Put `n` queens on an `n x n` chessboard so that no queen can capture another, and return every
way to do it.

A queen attacks every square in its row, in its column and on both of its diagonals, however far
away. So in a valid placement no two queens share a row, a column or a diagonal.

Write each placement as a list of `n` strings, one per row from top to bottom, with `"Q"` for a
queen and `"."` for an empty square. Return the placements in any order.

**Example 1**

```
Input:  n = 6
Output: [[".Q....", "...Q..", ".....Q", "Q.....", "..Q...", "....Q."],
         ["..Q...", ".....Q", ".Q....", "....Q.", "Q.....", "...Q.."],
         ["...Q..", "Q.....", "....Q.", ".Q....", ".....Q", "..Q..."],
         ["....Q.", "..Q...", "Q.....", ".....Q", "...Q..", ".Q...."]]
```

A 6 x 6 board has exactly four placements. Here is the first:

```grid
_ Q _ _ _ _
_ _ _ Q _ _
_ _ _ _ _ Q
Q _ _ _ _ _
_ _ Q _ _ _
_ _ _ _ Q _
highlight: 0,1 1,3 2,5 3,0 4,2 5,4
caption: one queen in every row and every column, and none share a diagonal
```

The other three are this one turned or mirrored.

**Example 2**

```
Input:  n = 3
Output: []
```

Three queens would need one in each row. A queen in the middle of the top row attacks the whole
middle row. A queen in a top corner leaves one safe square in the middle row, and a queen there
attacks every square of the bottom row that the first queen doesn't.

**Constraints**

- `1 <= n <= 9`
