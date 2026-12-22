## Understand the problem

A rectangle covers some run of neighbouring bars, and it can be no taller than the **shortest** bar
in that run. So its area is

> (lowest height in the run) × (number of bars in the run)

and we want the largest value over all runs. In Example 1 the runs compete like this:

| Bars | Heights | Lowest | Width | Area |
|---|---|---|---|---|
| 3 | 5 | 5 | 1 | 5 |
| 2 to 4 | 4, 5, 4 | 4 | 3 | **12** |
| 2 to 5 | 4, 5, 4, 2 | 2 | 4 | 8 |
| 0 to 5 | all | 1 | 6 | 6 |

A wider run is never taller, so there is a trade-off, and neither the tallest bar nor the widest run
has to win.

Cases worth saying out loud:

- **A bar of height 0** splits the histogram: no rectangle crosses it (Example 3).
- **All bars equal**: the answer is the whole width times the height.
- **Rising bars**, like `[1, 2, 3, 4, 5]`: no bar is ever followed by a shorter one. The answer, 9,
  is easy to miss if you only measure when a shorter bar turns up.

## Brute force: every run

Fix the left end, move the right end along, and keep the lowest height so far:

```python
best = 0
for i in range(len(heights)):
    lowest = heights[i]
    for j in range(i, len(heights)):
        lowest = min(lowest, heights[j])
        best = max(best, lowest * (j - i + 1))
```

That's **O(n²)**: 5 billion runs for 100,000 bars.

## Step 1: let each bar set the height

Most of those runs are hopeless. The best rectangle can't be made taller, so it is exactly as tall
as some bar inside it, and it can't be made wider at that height. So there are only **n candidates**,
one per bar: take the bar's full height and stretch as far as possible both ways.

What stops the stretching is the first **shorter** bar on each side. For bar 2 in Example 1, height
4:

```array
label: heights
values: 3 1 4 5 4 2
pointers: left=1 bar=2 right=5
highlight: 2..4
caption: bar 2 stretches over bars 2 to 4: width 5 - 1 - 1 = 3, area 4 × 3 = 12
```

With `left` and `right` the positions of those shorter bars, the rectangle covers everything
strictly between them: `right - left - 1` bars. If there's no shorter bar on the left, `left` is -1;
if there's none on the right, `right` is n.

Finding `left` and `right` by scanning is still O(n) per bar. But "the nearest smaller element, for
every element" is what a
[monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks) finds in one pass.

## Step 2: the stack finds both edges

Go from left to right, and keep a stack of the bars **whose rectangle can still grow**: no shorter
bar has come after them yet. When a new bar arrives:

- Every **taller** bar on the stack stops here. The new bar is its `right`.
- Bars of the same height or shorter can stretch over the new bar, so they stay.

So taller bars never have a shorter one above them, and the heights on the stack only go up (or
stay level) from bottom to top.

That order gives the left edge too. When a bar is popped, look at the bar **now on top**. It's not
taller, and everything that stood between the two has been popped, so it was taller. That makes the
new top the popped bar's `left`. One pop, both edges.

Example 1, at the two moments when most happens. Each cell is a bar, as position:height:

```array
label: stack
direction: vertical
values: 1:1 2:4 3:5
pointers: top=2
caption: bar 4 (height 4) arrives: only bar 3 is taller
---
label: stack
direction: vertical
values: 1:1 2:4 4:4
pointers: top=2
highlight: 2
caption: bar 3 popped: left = 2, right = 4, width 1, area 5. Push bar 4
```

```array
label: stack
direction: vertical
values: 1:1 2:4 4:4
pointers: top=2
caption: bar 5 (height 2) arrives: bars 4 and 2 are taller
---
label: stack
direction: vertical
values: 1:1 2:4
pointers: top=1
caption: bar 4 popped: left = 2, right = 5, width 2, area 8
---
label: stack
direction: vertical
values: 1:1 5:2
pointers: top=1
highlight: 1
caption: bar 2 popped: left = 1, right = 5, width 3, area 12. Push bar 5
```

At the end of the list, bars 1 and 5 are still on the stack: nothing shorter ever came. Their
rectangles reach the right-hand end, so `right` is n = 6. Instead of a second loop for them, pretend
there's one more bar of height **0** at position n. It's shorter than every real bar, so it pops
them all: bar 5 with area 2 × 4 = 8, then bar 1 with area 1 × 6 = 6. The best is 12.

### What about equal bars?

Bars 2 and 4 are both 4 tall, and the true `left` of bar 4 is bar 1, not bar 2. So bar 4 was measured
too narrow: 2 wide instead of 3. That does no harm. Bar 2 stayed on the stack below it, is popped
next, and gets the full width. Of several equal bars, the **first** always measures the rectangle
they share.

## The solution

```solution
```

**Why it's correct.** Every bar is pushed once, and the final 0 makes sure that every bar taller
than 0 is popped. Each pop measures a rectangle that really fits: all the bars strictly between
`left` and `i` are at least as tall as the popped one. And for the best rectangle, the first of its
lowest bars is measured with its full width, so the best area is among those we compare.

## Complexity

- **Time: O(n).** Each bar is pushed once and popped at most once, so the `while` loop runs at most
  n times over the whole pass, however unevenly. That's an
  [amortized](#/algo/learn/complexity/amortized-analysis) argument.
- **Space: O(n).** Rising bars all wait on the stack until the end.

## Pitfalls and variations

- **Using `i - popped` as the width.** The rectangle also stretches to the **left** of the popped
  bar, over taller bars that are long gone. In `[2, 6, 5, 3, 3]`, the first 3 also covers the 6 and
  the 5: area 3 × 4 = 12. The left edge is the new top of the stack, not the popped position.
- **Forgetting the bars left at the end.** Without the final 0 (or a second loop), rising bars are
  never measured: `[1, 2, 3, 4, 5]` returns 0.
- **An empty stack after a pop** means that nothing to the left is shorter, so `left` is -1, not 0.
- **Overflow.** 10^5 bars of height 10^4 make 10^9, which just fits in a 32-bit `int`. With larger
  heights, Java needs `long` and C++ needs `long long`.

**Two passes instead of one.** If the double use of a pop is hard to explain under pressure, fill two
lists, `left` and `right`, with one simple stack pass each, as in
[Next Greater Element in a Circular Array](#/algo/problem/a53_next_greater_element_circular), and
then take the maximum of `heights[i] * (right[i] - left[i] - 1)`. It's also O(n), and easier to
debug.

**Split at the lowest bar.** Take the whole width at the lowest height, then solve the left and right
parts in the same way. It's natural, but on sorted bars each split removes only one bar: O(n²).

**With union-find.** Add the bars from tallest to shortest, joining each to the neighbours already
there. When a bar goes in, its group is exactly the run it can stretch over, so the area is its
height times the group's size. The sort makes it O(n log n). See
[union-find](#/algo/learn/data-structures/union-find).

**Follow-up: the largest rectangle of 1s in a grid.** This is the classic next question. Treat each
row as the ground, and let each column's height be the number of 1s straight up from it. Every row is
then a histogram:

```python
def maximalRectangle(self, grid: list[list[int]]) -> int:
    heights = [0] * len(grid[0])
    best = 0
    for row in grid:
        heights = [h + 1 if cell else 0 for h, cell in zip(heights, row)]
        best = max(best, self.largestRectangleArea(heights))
    return best
```

```grid
rowlabels: "row 0" "row 1" "row 2" heights
1 0 1 1 0
1 1 1 1 1
0 1 1 1 1
0 2 3 3 2
highlight: 1,1 1,2 1,3 1,4 2,1 2,2 2,3 2,4
caption: standing on row 2, the best is columns 1 to 4 at height 2: area 8
```

One O(cols) pass per row makes O(rows × cols) in total.
