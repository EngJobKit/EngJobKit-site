You play snakes and ladders on an `n x n` board. The squares are numbered `1` to `n²` in a zigzag
that starts at the **bottom-left**: the bottom row runs left to right, the row above it right to
left, and so on, alternating. On a 4 x 4 board:

```grid
16 15 14 13
9 10 11 12
8 7 6 5
1 2 3 4
caption: square numbers on a 4 x 4 board
```

`board[r][c]` describes the square drawn in row `r` (row 0 is the **top** row) and column `c`. It is
`-1` for an ordinary square. Otherwise the square is the bottom of a ladder or the head of a snake,
and `board[r][c]` is the square it takes you to.

You start on square 1. In each move you pick a number from 1 to 6 (as if you could choose what the
die shows) and move forward that many squares, but never past square `n²`. If you land on a ladder
or a snake, you must follow it. A move follows **at most one** ladder or snake: if its end is the
start of another one, you stay where the first one left you.

Return the fewest moves needed to reach square `n²`, or `-1` if it can't be reached.

**Example 1**

```
Input:  board = [[-1,  6, -1, -1],
                 [-1, -1, -1, -1],
                 [-1, -1, -1, -1],
                 [-1, -1, 14, -1]]
Output: 2
```

Square 3 has a ladder to 14, and square 15 a snake down to 6. Move 1: go 2 squares to square 3 and
climb to 14. Move 2: go 2 squares to 16. (Going 1 square from 14 would land on the snake.)

```grid
16 15 14 13
9 10 11 12
8 7 6 5
1 2 3 4
highlight: 3,2 0,2
path: 3,0 3,2 0,2 0,0
caption: 1, then 3 and up the ladder to 14, then 16
```

**Example 2**

```
Input:  board = [[-1, -1, -1, -1],
                 [-1, -1, -1, 16],
                 [-1, -1, -1, -1],
                 [-1, 12, -1, -1]]
Output: 2
```

Square 2 has a ladder to 12, and square 12 has a ladder to 16. Climbing from 2 stops at 12, since
one move follows only one ladder; the second move then goes 4 squares to 16.

**Example 3**

```
Input:  board = [[-1, -1, -1,  2],
                 [ 2,  2,  2,  2],
                 [ 2, -1, -1, -1],
                 [-1, -1, -1, -1]]
Output: -1
```

Squares 8 to 13 are all snakes back to square 2. From square 7 or below, every move that gets past
7 lands on one of them, so square 16 can't be reached.

**Constraints**

- `n == len(board) == len(board[r])` and `2 <= n <= 20`
- `board[r][c]` is `-1` or a square number from `1` to `n²`
- Squares `1` and `n²` are ordinary (`-1`).
