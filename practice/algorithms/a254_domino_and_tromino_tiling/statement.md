You have a board 2 cells tall and `n` cells wide, and an unlimited supply of two kinds of tile:

- a **domino**, two cells side by side, which can lie flat or stand upright;
- an **L-tromino**, three cells of a 2×2 square (the square with one corner missing), in any of
  its four rotations.

Count the ways to cover every cell of the board with tiles, with no overlaps and nothing sticking
out. Two tilings are different when some two neighbouring cells are covered by one tile in one
tiling and by two different tiles in the other. The count grows quickly, so return it modulo
`10^9 + 7`.

**Example 1**

```
Input:  n = 2
Output: 2
```

Two upright dominoes, or two flat ones. A tromino would leave a single cell, which no tile fits.

```grid
A B
A B
caption: two upright dominoes
---
A A
B B
caption: two flat dominoes
```

**Example 2**

```
Input:  n = 4
Output: 11
```

Five tilings use only dominoes. The other six use a pair of trominoes, each pair in two
mirror-image orientations: locked together at the left end, locked together at the right end, or
one at each end with a flat domino between them.

**Example 3**

```
Input:  n = 1
Output: 1
```

One upright domino.

**Constraints**

- `1 <= n <= 1000`
