You are given an `m x n` grid of letters, `board`, and a list of different strings, `words`.
Return the words that can be spelled by walking through the grid, in any order.

A walk may start at any cell. Each step goes to a cell directly above, below, left or right of
the current one (not diagonally), and a walk may not use the same cell twice. Each word is
searched for on its own, so different words may use the same cells. Return a word once, even if
several walks spell it.

**Example 1**

```
Input:  board = [["S", "T", "A", "R"],
                 ["O", "N", "E", "K"],
                 ["L", "I", "P", "S"]],
        words = ["STAR", "LINE", "LINEAR", "LINEN"]
Output: ["STAR", "LINE", "LINEAR"]
```

```grid
S T A R
O N E K
L I P S
highlight: 0,0 0,1 0,2 0,3
path: 0,0 0,1 0,2 0,3
caption: STAR
---
S T A R
O N E K
L I P S
highlight: 2,0 2,1 1,1 1,2 0,2 0,3
path: 2,0 2,1 1,1 1,2 0,2 0,3
caption: LINEAR, with LINE on the way
```

`LINEN` needs a second N beside the E, and the board has only one N.

**Example 2**

```
Input:  board = [["N", "O"],
                 ["O", "N"]],
        words = ["ON", "NOON", "NONO"]
Output: ["ON", "NONO"]
```

`ON` can be spelled in four ways and is returned once. `NOON` needs two O's side by side, and
these touch only at a corner.

**Constraints**

- `1 <= m, n <= 12`
- `1 <= len(words) <= 10^4`
- `1 <= len(words[i]) <= 12`
- `board` and `words` contain only uppercase English letters, and the words are all different.
