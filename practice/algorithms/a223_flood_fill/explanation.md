## Understand the problem

The pixels to repaint are the starting pixel plus everything joined to it, edge to edge, through
pixels of the **starting pixel's original colour**. In graph terms, that is the
[connected component](#/algo/learn/data-structures/graphs) of the start pixel, where pixels are
joined only if they share an edge and have that colour.

In Example 1 the start pixel `(0, 1)` is a 3, so the fill covers the seven 3s it can reach. The
0 at `(1, 1)` blocks the direct way down, but the fill gets round it on the left:

```grid
3 3 0 1
3 0 3 1
3 3 3 1
highlight: 0,1 0,0 1,0 2,0 2,1 2,2 1,2
caption: the component of (0, 1): every 3 reachable through other 3s
```

Cases worth saying out loud:

- **The new colour equals the old one** (Example 3): nothing changes. This case breaks the
  simplest code (see below).
- **Corners don't connect** (Example 2).
- **Other pixels of the same colour that aren't connected** keep their colour.
- **The new colour may already appear next to the region.** The fill must keep comparing with the
  *original* colour, so it doesn't run on into a neighbouring region that happens to have the new
  colour.

## Brute force: grow the region one sweep at a time

Mark the start pixel. Then sweep the whole image and mark every pixel of the original colour that
has a marked neighbour; repeat until a sweep marks nothing, and repaint the marked pixels.

It is correct, but a sweep may mark just one new pixel. A region that winds through the image
needs about one sweep per pixel along it, and each sweep looks at all `m · n` pixels:
**O((m · n)²)**. Nobody would write it, but it shows the waste: every sweep re-examines pixels
far from where the region is growing.

## The key insight: search outwards from the start

Only pixels next to the ones just reached can join the region. A
[depth-first search](#/algo/learn/patterns/graph-traversal) does exactly that: start at
`(sr, sc)`, and from each pixel reached, try its four neighbours, continuing into those that
still have the original colour.

Repainting is also the visited mark. Once a pixel holds the new colour it no longer matches the
original, so the search won't enter it again. On Example 1, painting each pixel as it is pushed:

```grid
5 5 0 1
3 0 3 1
3 3 3 1
highlight: 0,1 0,0
caption: paint (0, 1). Its only matching neighbour is (0, 0): paint it
---
5 5 0 1
5 0 3 1
5 5 3 1
highlight: 1,0 2,0 2,1
caption: down the left column and along the bottom row
---
5 5 0 1
5 0 5 1
5 5 5 1
highlight: 2,2 1,2
caption: up into (1, 2). No matching neighbour is left: seven pixels painted
```

That shortcut has one trap. If the new colour equals the original, a repainted pixel still
matches, so it is pushed again, and again: the search never ends. Check for it first and return
the image unchanged.

## The solution

```solution
```

**Why it is correct.** The search only ever steps between edge-adjacent pixels of the original
colour, so it paints nothing outside the component. It tries every neighbour of every pixel it
paints, so it misses nothing inside it. Each pixel is painted once, when pushed, and a painted
pixel never matches again (the colours differ, thanks to the early return), so the stack empties.

What to watch for:

- **The early return** when `image[sr][sc] == color`, which is what makes repainting safe as a
  visited mark.
- **Save the original colour** before painting the start pixel, and compare with it, not with
  `color`.
- **Recursion depth.** The recursive version is the classic four-liner, but it nests one call per
  pixel along the path it follows, and on a one-colour image that path can cover every pixel:
  2,500 calls on a 50 x 50 image. Python stops at about 1,000 by default, and Java and C++ in the
  browser manage a few thousand. The tests keep the regions that would make the recursion deep
  under 1,000 pixels, so a recursive fill passes, but the explicit stack can't overflow. See
  [the call stack](#/algo/learn/complexity/the-call-stack).
- **A queue works too.** Breadth-first search paints the region in rings around the start
  instead of along a path.

## Complexity

- **Time: O(m · n).** Each pixel is painted and pushed at most once and checks its four
  neighbours.
- **Space: O(m · n)** for the stack in the worst case, when the region is most of the image. The
  image itself holds the visited marks.

## Pitfalls and variations

- **An endless loop when the colour doesn't change**, the classic bug in this problem.
- **Comparing with the new colour** instead of the original one.
- **Spreading diagonally.** Paint programs offer an 8-connected fill as an option; here only the
  four edge neighbours count.
- **Scanline fill.** Paint programs fill a whole horizontal run of matching pixels at once and
  push only the runs above and below it, which keeps the stack far smaller than one entry per
  pixel.
- **Flood fill is the building block** of [Number of Islands](#/algo/problem/a218_number_of_islands)
  (one fill per island), [Max Area of Island](#/algo/problem/a219_max_area_of_island) (count the
  pixels filled) and [Surrounded Regions](#/algo/problem/a222_surrounded_regions) (fill from the
  border).
