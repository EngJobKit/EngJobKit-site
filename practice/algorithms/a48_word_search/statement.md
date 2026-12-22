You are given an `m x n` grid of letters, `board`, and a string `word`. Return `True` if the word
can be spelled by walking through the grid, and `False` if it can't.

The walk may start at any cell. Each step goes to a cell directly above, below, left or right of
the current one (not diagonally), and the walk may not use the same cell twice.

**Example 1**

```
Input:  board = [["C", "A", "R", "T"],
                 ["O", "N", "E", "S"],
                 ["D", "E", "B", "U"]],
        word = "CANES"
Output: True
```

```grid
C A R T
O N E S
D E B U
highlight: 0,0 0,1 1,1 1,2 1,3
path: 0,0 0,1 1,1 1,2 1,3
caption: C, A, N, E, S
```

**Example 2**

```
Input:  board = [["C", "A", "R", "T"],
                 ["O", "N", "E", "S"],
                 ["D", "E", "B", "U"]],
        word = "ERE"
Output: False
```

The only R has one E beside it. Spelling `ERE` would mean stepping back onto that E, and a cell
can be used only once.

**Example 3**

```
Input:  board = [["C", "A", "R", "T"],
                 ["O", "N", "E", "S"],
                 ["D", "E", "B", "U"]],
        word = "TEA"
Output: False
```

T, E and A touch only at their corners, and diagonal steps aren't allowed.

**Constraints**

- `1 <= m, n <= 8`
- `1 <= len(word) <= 16`
- `board` and `word` contain only uppercase English letters.
