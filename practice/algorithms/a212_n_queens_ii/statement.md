Count the ways to put `n` queens on an `n x n` chessboard so that no queen can capture another.

A queen attacks every square in its row, in its column and on both of its diagonals, however far
away. So in a valid placement no two queens share a row, a column or a diagonal. Two placements
are different if some square holds a queen in one and not in the other, so a placement and its
mirror image count separately.

**Example 1**

```
Input:  n = 5
Output: 10
```

Two of the ten placements:

```grid
Q _ _ _ _
_ _ Q _ _
_ _ _ _ Q
_ Q _ _ _
_ _ _ Q _
highlight: 0,0 1,2 2,4 3,1 4,3
caption: queens in columns 0, 2, 4, 1, 3 from the top
---
Q _ _ _ _
_ _ _ Q _
_ Q _ _ _
_ _ _ _ Q
_ _ Q _ _
highlight: 0,0 1,3 2,1 3,4 4,2
caption: queens in columns 0, 3, 1, 4, 2: the first, flipped along a diagonal
```

**Example 2**

```
Input:  n = 6
Output: 4
```

A bigger board doesn't always have more placements: six has fewer than five.

**Example 3**

```
Input:  n = 2
Output: 0
```

Two queens on a 2 x 2 board always share a row, a column or a diagonal.

**Constraints**

- `1 <= n <= 10`
