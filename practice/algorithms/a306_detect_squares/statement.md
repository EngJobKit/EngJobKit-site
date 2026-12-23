Points on a grid arrive one at a time, and you are asked how many squares they make with a given
point. Implement the class `DetectSquares`:

- `DetectSquares()` starts with no points.
- `add(point)` adds the point `[x, y]`. The same point can be added more than once, and every copy
  counts as a separate point.
- `count(point)` returns the number of ways to choose three added points that, together with the
  query point `[x, y]`, are the four corners of a square with **positive area** and sides parallel
  to the axes. The query point is not added.

Choices that use different copies of a point are different, so a corner with three copies makes
three times as many squares. Rectangles that aren't squares don't count, and neither do tilted
squares.

`add` should take constant time, and `count` no more than one look at each distinct stored point.

Each test makes a sequence of calls on one new `DetectSquares` and checks what every call returns.
In the examples, `->` shows a call's result; `add` returns nothing.

**Example 1**

```
DetectSquares()
add([1, 1])
add([1, 4])
add([4, 1])
count([4, 4])  -> 1
count([4, 5])  -> 0
add([4, 1])
count([4, 4])  -> 2
```

`[1, 1]`, `[1, 4]` and `[4, 1]` make a 3 by 3 square with `[4, 4]`. No three points make a square
with `[4, 5]`. Once `[4, 1]` has a second copy, the square can use either copy, so the count is 2.
Each cell below shows how many copies of a point there are, with `Q` at the query:

```grid
collabels: 0 1 2 3 4 5
rowlabels: 5 4 3 2 1 0
. . . . . .
. 1 . . Q .
. . . . . .
. . . . . .
. 1 . . 2 .
. . . . . .
path: 1,1 1,4 4,4 4,1 1,1
caption: y grows upward; the square uses either copy of [4, 1]
```

**Example 2**

```
DetectSquares()
add([0, 0])
add([0, 2])
add([2, 0])
add([4, 0])
add([4, 2])
count([2, 2])  -> 2
count([0, 2])  -> 0
```

`[2, 2]` is a corner of two squares of side 2: one with `[0, 0]`, `[0, 2]` and `[2, 0]`, and one
with `[2, 0]`, `[4, 0]` and `[4, 2]`. For `[0, 2]`, the points `[0, 0]`, `[4, 0]` and `[4, 2]`
make a rectangle 4 wide and 2 tall, which is not a square, and the square of side 2 would need a
point at `[2, 2]`. That `[0, 2]` itself was added makes no difference.

**Constraints**

- `point` has two coordinates, and `0 <= x, y <= 1000`.
- At most `3000` calls in total.
