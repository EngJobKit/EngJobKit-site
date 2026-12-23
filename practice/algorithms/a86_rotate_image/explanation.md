## Understand the problem

Start with where one value goes. Turn the square a quarter clockwise: the top row (row 0) ends up
as the right column (column `n - 1`), row 1 as the column next to it, and so on, so row `r`
becomes column `n - 1 - r`. Along a row, the leftmost value ends up at the top, so column `c`
becomes row `c`:

> **Key idea.** A clockwise quarter turn moves `(r, c)` to `(c, n - 1 - r)`.

```grid
collabels: 0 1 2 3
rowlabels: 0 1 2 3
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 16
highlight: 1,0 1,1 1,2 1,3
caption: row 1 ...
---
collabels: 0 1 2 3
rowlabels: 0 1 2 3
13 9 5 1
14 10 6 2
15 11 7 3
16 12 8 4
highlight: 0,2 1,2 2,2 3,2
caption: ... becomes column 2 = n - 1 - 1, read top to bottom
```

A 1 x 1 matrix doesn't change, and in an odd-sized matrix the centre stays put. The real
constraint is space: the rotation must happen inside `matrix`.

## Brute force: build the rotated copy

With a second matrix it is one line of index arithmetic:

```python
rotated = [[0] * n for _ in range(n)]
for r in range(n):
    for c in range(n):
        rotated[c][n - 1 - r] = matrix[r][c]
for r in range(n):
    matrix[r][:] = rotated[r]  # copy back into the caller's matrix
```

**O(n²) time**, which is the best possible (every value moves), and **O(n²) extra space**, which
is what the interviewer wants gone. Writing `matrix[c][n - 1 - r] = matrix[r][c]` directly
doesn't work: it overwrites a value that hasn't moved yet, and that value is lost. In Example 2,
writing the `7` from `(0, 0)` to `(0, 2)` destroys the `3` there before it has gone anywhere.

## The key insight: a rotation is two flips

The overwrite problem disappears if every step is a **swap**: a swap moves two values and loses
neither. Two flips of a square are made of swaps, and doing one after the other is a rotation:

- **Transpose** (flip over the main diagonal): `(r, c)` goes to `(c, r)`. Swap each cell above
  the diagonal with its mirror image below it.
- **Mirror left to right**: `(c, r)` goes to `(c, n - 1 - r)`. Reverse each row, with
  [two pointers](#/algo/learn/patterns/two-pointers) swapping their way in from the ends.

Together they send `(r, c)` to `(c, n - 1 - r)`, exactly the rotation. On Example 2:

```grid
7 0 3
5 9 2
8 6 4
highlight: 0,1 0,2 1,2
caption: start: the cells above the diagonal each swap with their mirror
---
7 5 8
0 9 6
3 2 4
highlight: 0,0 1,1 2,2
caption: transposed: the diagonal didn't move, rows became columns
---
8 5 7
6 9 0
4 2 3
highlight: 0,2 1,2 2,2
caption: each row reversed: the old top row 7 0 3 is now the right column
```

The transpose must visit each pair once. Loop `c` from `r + 1`: if `c` ran over every column,
the pair `(0, 1)` and `(1, 0)` would be swapped at `(0, 1)` and again at `(1, 0)`, and the matrix
would come back unchanged.

### The other way: rotate four cells at a time

The rotation moves values round in cycles of four: `(r, c)` to `(c, n - 1 - r)` to
`(n - 1 - r, n - 1 - c)` to `(n - 1 - c, r)` and back. Each ring of the square (its outer layer,
then the next one in) splits into such cycles:

```grid
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 16
highlight: 0,0 0,3 3,3 3,0
path: 0,0 0,3 3,3 3,0 0,0
caption: the corners form one cycle: 1 -> 4's place -> 16's -> 13's
---
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 16
highlight: 0,1 1,3 3,2 2,0
path: 0,1 1,3 3,2 2,0 0,1
caption: 2, 8, 15 and 9 form the next
```

Save one value of the cycle, then move the other three into place, each into the spot just
freed:

```python
for r in range(n // 2):  # each ring
    for c in range(r, n - 1 - r):  # each cycle on the ring's top side
        top = matrix[r][c]
        matrix[r][c] = matrix[n - 1 - c][r]  # left -> top
        matrix[n - 1 - c][r] = matrix[n - 1 - r][n - 1 - c]  # bottom -> left
        matrix[n - 1 - r][n - 1 - c] = matrix[c][n - 1 - r]  # right -> bottom
        matrix[c][n - 1 - r] = top  # top -> right
```

This moves each value exactly once instead of twice, but the indices are easy to get wrong under
pressure. The two flips are simpler to write and to explain, and are the version below.

## The solution

```solution
```

Why it works: after the transpose, `matrix[c][r]` holds the value that started at `(r, c)`. After
the mirror, that value sits at `(c, n - 1 - r)`, its place in the rotated image. Both steps only
swap values, so nothing is overwritten.

## Complexity

- **Time: O(n²).** The transpose does n(n - 1)/2 swaps and the mirror n²/2 at most. Every value
  must move, so nothing faster exists.
- **Space: O(1) extra.** One temporary value per swap.

All the approaches are O(n²) time, so the tests can't tell them apart by speed and check
correctness only. What the interviewer is checking is the in-place requirement: no second matrix
and no temporary copy of a row or column either.

## Pitfalls and variations

- **Transposing every pair**, which swaps everything twice and leaves the matrix unchanged.
- **Flipping in the wrong order.** Transpose then mirror each row is clockwise; mirror each row
  then transpose is anticlockwise.
- **Anticlockwise**: transpose, then reverse the order of the rows (which reverses every
  column), or mirror each row first and then transpose. Reversing the order of the rows *before*
  the transpose gives clockwise again.
- **180 degrees**: reverse the order of the rows, then reverse each row, or rotate twice.
- **A rectangular `m x n` image** becomes `n x m`, so it can't be done in place in the same
  matrix: build a new one.
- **Is one matrix a rotation of another?** Rotate up to three times and compare after each turn.
- **Layers** come up again in [Spiral Matrix](#/algo/problem/a85_spiral_matrix), which walks the
  same rings.
