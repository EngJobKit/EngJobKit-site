The Game of Life runs on an `m x n` board of cells, each either live (`1`) or dead (`0`). A cell's
neighbours are the up to eight cells around it: above, below, left, right and the four diagonals.
Cells beyond the edge of the board don't exist.

The next generation follows from the current one by these rules, applied to every cell at the
same moment:

- A live cell with **2 or 3** live neighbours stays live. With fewer it dies of loneliness, and
  with more it dies of overcrowding.
- A dead cell with **exactly 3** live neighbours becomes live. Otherwise it stays dead.

Change `board` in place to the next generation. The method returns nothing; the tests read
`board` after the call.

Every cell's fate depends only on the current generation, never on a neighbour's new state. The
interviewer will also ask for O(1) extra space: no copy of the board.

**Example 1**

```
Input:  board = [[0, 0, 0],
                 [1, 1, 1],
                 [0, 0, 0]]
Output: [[0, 1, 0],
         [0, 1, 0],
         [0, 1, 0]]
```

The middle cell has two live neighbours and survives. The two end cells have one each and die.
The dead cells above and below the middle have three live neighbours each and come to life, so
the bar turns from horizontal to vertical (and back again in the generation after).

```grid
0 0 0
1 1 1
0 0 0
highlight: 1,0 1,1 1,2
caption: now
---
0 1 0
0 1 0
0 1 0
highlight: 0,1 1,1 2,1
caption: next generation
```

**Example 2**

```
Input:  board = [[0, 1, 1, 0],
                 [1, 1, 0, 1],
                 [0, 1, 1, 1]]
Output: [[1, 1, 1, 0],
         [1, 0, 0, 1],
         [1, 1, 0, 1]]
```

The corner `(0, 0)` is dead with three live neighbours, so it comes to life. `(1, 1)` is live
with five live neighbours and dies of overcrowding. `(2, 3)` is live with two and survives.

**Example 3**

```
Input:  board = [[1, 1, 1],
                 [1, 1, 1],
                 [1, 1, 1]]
Output: [[1, 0, 1],
         [0, 0, 0],
         [1, 0, 1]]
```

Each corner has three live neighbours and survives. The edge cells have five and the centre has
eight, so they all die.

**Constraints**

- `1 <= m, n <= 25`
- `board[i][j]` is `0` or `1`.
