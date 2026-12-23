## Understand the problem

A square with sides parallel to the axes has corners `(x, y)`, `(x + d, y)`, `(x, y + d)` and
`(x + d, y + d)` for some side `d`, where `d` can be negative (the square then lies below or to
the left). The query supplies one corner, and `count` must find every way to pick the other three
from the added points, one copy for each corner.

Example 2's points, with the query `[2, 2]`. The cells show copies, with rows labelled by `y`:

```grid
collabels: 0 1 2 3 4
rowlabels: 2 1 0
1 . Q . 1
. . . . .
1 . 1 . 1
path: 0,2 0,4 2,4 2,2 0,2
caption: one square of side 2, to the right of the query
---
collabels: 0 1 2 3 4
rowlabels: 2 1 0
1 . Q . 1
. . . . .
1 . 1 . 1
path: 0,2 0,0 2,0 2,2 0,2
caption: and its mirror image to the left: the count is 2
```

Things to get right:

- **Copies multiply.** Corners with 2, 3 and 4 copies make 2 × 3 × 4 = 24 squares.
- **Positive area.** Points at the query's own spot are never a corner of its square, however
  many copies are stored there.
- **Squares only**: three corners of a rectangle are not enough, and tilted squares don't count.
- **Edges of the plane.** A square to the left of `x = 0` has corners at negative coordinates,
  where no point can be.

## Brute force

The most direct count tries every triple of stored points: O(n³) per `count`. A better first
attempt uses the diagonal. Pick a stored point as the corner across from the query; if it really
is diagonal (`|px - x| == |py - y| > 0`), the other two corners are known, so count them:

```python
def count(self, point: list[int]) -> int:
    x, y = point
    total = 0
    for px, py in self.points:  # every copy of every point
        if px != x and abs(px - x) == abs(py - y):
            total += self.points.count((x, py)) * self.points.count((px, y))
    return total
```

Each diagonal partner costs two scans of the list, so a `count` is **O(n²)** in the worst case,
when many points sit on the query's diagonals. The timed hidden test crowds 1,500 points into a 31
by 31 corner of the plane and then asks 1,500 counts. This version needs about 2 seconds there.

## A hash map of copies

The repeated `list.count` calls are the waste: the number of copies of a point is a lookup, if
you keep a [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from each point to its
copies. Then walk the **distinct** points as diagonal partners:

```python
for (px, py), n in self.copies.items():
    if px != x and abs(px - x) == abs(py - y):
        total += n * self.copies[x, py] * self.copies[px, y]
```

That makes `count` **O(D)** for `D` distinct points, and `add` O(1). It is the answer most
interviewers expect, and it passes the timed test in well under a tenth of a second.

## The key insight: start from the query's column

The diagonal walk still visits every distinct point, though only the few on the query's two
diagonals matter. Look at the square from a different corner. Every square with a corner at
`(x, y)` has another corner straight above or below it, `(x, py)`, in the query's own column. That
corner fixes the side, `d = py - y`, and leaves exactly two squares: one with its other corners at
`(x + d, y)` and `(x + d, py)`, and its mirror image at `(x - d, y)` and `(x - d, py)`.

So keep, beside the copies, a map from each `x` to the `y` values in that column, and walk only
the query's column. Here are the two structures through Example 1:

| Call | `copies` afterwards | `columns` afterwards | Result |
|---|---|---|---|
| `add([1, 1])` | `(1,1): 1` | `1: {1: 1}` | |
| `add([1, 4])` | `(1,1): 1, (1,4): 1` | `1: {1: 1, 4: 1}` | |
| `add([4, 1])` | `(1,1): 1, (1,4): 1, (4,1): 1` | `1: {1: 1, 4: 1}, 4: {1: 1}` | |
| `count([4, 4])` | | column 4 holds `y = 1`, so `d = -3`: corners `(1, 4)` and `(1, 1)` give 1 × 1 × 1; `x - d = 7` gives nothing | `1` |
| `add([4, 1])` | `(4,1): 2` | `4: {1: 2}` | |
| `count([4, 4])` | | the same square, now with 2 copies of `(4, 1)`: 2 × 1 × 1 | `2` |

A `count` now costs one step per distinct `y` in the query's column, however many points the rest
of the plane holds.

## The solution

```solution
```

**Why it's correct.** Take any square with a corner at the query. Its corners in the query's
column are the query and exactly one other, `(x, py)` with `py != y`, so the loop meets the square
exactly once, at that `py`. There `d = py - y`, and the square's other column is either `x + d` or
`x - d`; since `d` isn't 0 these are different columns, so each square is counted under exactly
one of them. The product counts every choice of one copy per corner.

What to watch for:

- **Skip `d = 0`.** Copies stored at the query's own spot would otherwise make squares of side 0.
- **Multiply, don't add**, the copies of the three corners.
- **Look up without inserting.** A `Counter` returns 0 for a missing key and stores nothing; a
  `defaultdict(int)` would add an entry for every corner that was ever looked up.
- **Off the edge.** `x - d` or `x + d` can fall outside 0 to 1000. A hash map just has nothing
  there; the Java and C++ solutions, which use a 1001 by 1001 table, check the range first.

## Complexity

With `k` the number of distinct `y` values in the query's column (at most 1,001) and `D` the number
of distinct points:

| Method | Time | Diagonal walk, for comparison |
|---|---|---|
| `DetectSquares()` | O(1) | O(1) |
| `add(point)` | O(1) | O(1) |
| `count(point)` | O(k) | O(D) |

Space is **O(D)**: one entry per distinct point in each map. The Java and C++ versions trade that
for a fixed table of 1001 × 1001 counters (4 MB), which is faster to index than a hash map.

## Pitfalls and variations

- **Counting rectangles.** Checking that the other three corners exist, without checking that the
  width equals the height, counts rectangles too: Example 2's `[0, 2]` would get 1.
- **Counting each square twice**, for example by walking both the query's column and its row.
  Each square should be found from exactly one place.
- **Using the query's own copies.** The query isn't one of the three chosen points, even if it was
  also added.
- **Follow-up: count rectangles with sides parallel to the axes.** Walk the query's column for the
  second corner's `y` and the query's row for the third corner's `x`, and check the fourth corner:
  O(column × row) per count.
- **Follow-up: tilted squares too.** From the query and any other point, the two squares with that
  side are found by turning the vector between them a quarter turn each way, so the other two
  corners are known: O(D) per count, with the same hash map of copies.
- **Follow-up: remove a point.** Decrement its copies, and drop its `y` from the column when they
  reach 0.

Using tuples of coordinates as keys is covered under
[hashing](#/algo/learn/patterns/hashing), and starting from a correct
[brute force](#/algo/learn/approach/brute-force-first) before removing its waste is how this
problem is usually solved live.
