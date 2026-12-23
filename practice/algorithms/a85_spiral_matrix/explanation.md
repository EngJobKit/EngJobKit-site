## Understand the problem

Walk the outer ring clockwise from the top-left corner, then the ring inside it, and so on. Each
ring is four straight runs: right along its top row, down its right column, left along its bottom
row, up its left column.

| `matrix` | Spiral order |
|---|---|
| `[[1, 2], [3, 4]]` | `[1, 2, 4, 3]` |
| `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]` | `[1, 2, 3, 6, 9, 8, 7, 4, 5]` |
| `[[1, 2, 3, 4]]` | `[1, 2, 3, 4]` |
| `[[1], [2], [3]]` | `[1, 2, 3]` |

The square cases are easy to get right. The trouble is the matrices that aren't square: the last
ring of a wide matrix is a single row, and of a tall one a single column, and those rings have
no "way back". Example 1 (3 x 4) ends with the row `4, 8`; a 5 x 3 matrix ends with a column.
[Work these by hand](#/algo/learn/approach/clarify-and-work-examples) before coding: they are
where almost every bug lives.

## Brute force: walk and turn

Simulate someone walking the spiral. Keep a direction (right, down, left, up) and a `visited`
grid. Step forward; when the next cell is off the matrix or already visited, turn right instead.
Stop after `m * n` cells.

```python
dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up
visited = [[False] * n for _ in range(m)]
r = c = d = 0
for _ in range(m * n):
    out.append(matrix[r][c])
    visited[r][c] = True
    nr, nc = r + dirs[d][0], c + dirs[d][1]
    if not (0 <= nr < m and 0 <= nc < n) or visited[nr][nc]:
        d = (d + 1) % 4  # blocked: turn clockwise
        nr, nc = r + dirs[d][0], c + dirs[d][1]
    r, c = nr, nc
```

This is a good answer: **O(m · n) time**, and it handles every shape without special cases. Its
cost is **O(m · n) extra space** for `visited` (or it marks visited cells by overwriting the
input, which an interviewer may not allow).

Python offers a shorter trick: pop the top row, turn the rest of the matrix a quarter turn
anticlockwise with `zip`, repeat. It's neat, but each turn copies everything left, so it is about
O(m · n · (m + n)) time.

## The key insight: the unvisited cells are always a rectangle

After each straight run, the cells left to visit still form a rectangle; the run just removed one
of its sides. So four numbers describe everything that's left: `top` and `bottom` (the first and
last unvisited rows) and `left` and `right` (the first and last unvisited columns). Walk a side,
then move that boundary in by one.

Example 1 (visited cells dimmed, the current run highlighted):

```grid
5 1 9 11
2 4 8 10
13 3 6 7
highlight: 0,0 0,1 0,2 0,3
caption: top row 5 1 9 11, then top = 1
---
5 1 9 11
2 4 8 10
13 3 6 7
dim: 0,0 0,1 0,2 0,3
highlight: 1,3 2,3
caption: right column 10 7, then right = 2
---
5 1 9 11
2 4 8 10
13 3 6 7
dim: 0,0 0,1 0,2 0,3 1,3 2,3
highlight: 2,2 2,1 2,0
caption: bottom row, backwards: 6 3 13, then bottom = 1
---
5 1 9 11
2 4 8 10
13 3 6 7
dim: 0,0 0,1 0,2 0,3 1,3 2,3 2,2 2,1 2,0
highlight: 1,0
caption: left column, upwards: 2, then left = 1
---
5 1 9 11
2 4 8 10
13 3 6 7
dim: 0,0 0,1 0,2 0,3 1,3 2,3 2,2 2,1 2,0 1,0
highlight: 1,1 1,2
caption: ring 2 is rows 1..1, columns 1..2: top row 4 8, then top = 2
```

### The single-row and single-column rings

In the last frame the rectangle was one row, and walking its top row used it up: now
`top = 2 > bottom = 1`. The right-column loop does nothing (its range is empty). But the
bottom-row loop runs from `right` down to `left` on row `bottom = 1`, the row just walked, and
would output `8` again (and with a wider row, all of it). The left-column loop has the same
problem when the last ring is a single column.

So, inside one trip round the ring, check the rectangle is still there before walking back:
`if top <= bottom` before the bottom row and `if left <= right` before the left column. The
first two runs need no check, because the `while` condition was true just before them.

## The solution

```solution
```

Why it is correct: before each run the unvisited cells are exactly the rectangle
`top..bottom` x `left..right`, and each run outputs one full side of it, in spiral order, and
then removes that side. The two checks make sure a side is only walked when the rectangle is
non-empty, so no cell is output twice. The loop ends when the rectangle is empty, so every cell
is output once.

## Complexity

- **Time: O(m · n).** Every element is appended exactly once, with O(1) work.
- **Space: O(1) extra.** Four boundaries and loop variables. The output list holds `m * n` values,
  but it is the answer, so it isn't counted.

Every approach must output all `m * n` values, so the tests can't separate them by time; they
check correctness only. The interviewer is looking at whether the boundaries come out right first
time, on non-square inputs, without the extra `visited` grid.

## Pitfalls and variations

- **Missing the checks** for the bottom row and the left column: wide and tall matrices repeat
  elements. Test 3 x 5 and 5 x 3, not just squares. See [test it](#/algo/learn/approach/test-it).
- **Off-by-one ranges.** Python's `range` excludes its end, so the backwards runs are
  `range(right, left - 1, -1)` and `range(bottom, top - 1, -1)`.
- **Updating a boundary before its run is finished**, for example moving `top` inside the top-row
  loop.
- **Spiral Matrix II**: fill an `n x n` matrix with `1` to `n²` in spiral order. Same boundaries,
  writing instead of reading.
- **Anticlockwise, or starting from another corner**: the same four runs in a different order.
- **Rotating a matrix in place** goes layer by layer too, with the same ring boundaries; see
  [Rotate Image](#/algo/problem/a86_rotate_image).
