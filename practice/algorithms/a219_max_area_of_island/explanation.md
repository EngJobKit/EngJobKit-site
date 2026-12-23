## Understand the problem

Read the grid as a [graph](#/algo/learn/data-structures/graphs): each land cell is a node, joined
to the land directly above, below, left and right of it. An island is a connected component, and
its area is the number of nodes in it. We want the biggest component.

Here is Example 1 with every land cell replaced by the area of the island it belongs to:

```grid
3 3 0 0 0
3 0 0 5 5
0 0 5 5 0
0 1 0 5 0
highlight: 1,3 1,4 2,2 2,3 3,3
caption: islands of 3, 5 and 1 cells: the answer is 5
```

Cases worth saying out loud:

- **No land** gives 0 (Example 2). Code that takes `max` over an empty list of areas crashes
  instead.
- **Corners don't join** (Example 3): four corner cells and a centre cell are five islands of
  area 1.
- **Water inside an island isn't part of its area.** A ring of 20 land cells around a lake has
  area 20.
- **One island can be the whole grid**, in any shape, including a long winding one.

## Brute force: measure from every land cell

For each land cell, run a search ([DFS or BFS](#/algo/learn/patterns/graph-traversal)) over its
island, count the cells it reaches, and keep the largest count.

It is correct, but it measures each island once per cell in it. An island of `k` cells is searched
`k` times at `k` steps each, `k²` in all. A comb-shaped island of 1,275 cells, which fits in a
50 x 50 grid, costs 1.6 million steps, and a grid of solid land costs 2,500 × 2,500 = 6.25
million: **O((m · n)²)**.

## The key insight: measure each island once

Every search from inside the same island finds the same cells. So search each island only from
the first of its cells that a scan in reading order meets, and **mark every cell the search
reaches**. Later in the scan, a marked cell is skipped: its island has already been measured.

The search counts as it goes. Here it is on Example 1's largest island, starting from `(1, 3)`,
the first of its cells in reading order. Cells are marked when pushed, counted when popped, and
the stack's top is on the right:

```array
label: stack
values: "(1, 3)"
caption: start: push (1, 3) and mark it. area = 0
---
label: stack
values: "(2, 3)" "(1, 4)"
caption: pop (1, 3): area = 1. Push its land neighbours below and to the right
---
label: stack
values: "(2, 3)"
caption: pop (1, 4): area = 2. Its only land neighbour, (1, 3), is marked
---
label: stack
values: "(3, 3)" "(2, 2)"
caption: pop (2, 3): area = 3. Push (3, 3) below and (2, 2) to the left
---
label: stack
values: "(3, 3)"
caption: pop (2, 2): area = 4. No unmarked land next to it
---
label: stack
values: _
caption: pop (3, 3): area = 5. The stack is empty: the island has 5 cells
```

```grid
3 3 0 0 0
3 0 0 5 5
0 0 5 5 0
0 1 0 5 0
dim: 0,0 0,1 1,0
highlight: 1,3 1,4 2,2 2,3 3,3
caption: later in the scan, every marked cell is skipped
```

Island 1, found at `(0, 0)`, marked `(0, 1)` and `(1, 0)`, and island 2 marked `(1, 4)`,
`(2, 2)` and `(3, 3)`, so the scan passes over all of them without starting a new search.

Each cell is marked once and never searched again, so the total work over all islands is one
pass over the grid.

## The solution

```solution
```

**Why it is correct.** A search from a land cell reaches exactly the cells of its island, because
it steps only between edge-adjacent land cells and tries every such step. The first cell of each
island that the scan meets is unmarked (no search has entered that island yet), so each island is
measured exactly once, and its full area is compared with the best.

What to watch for:

- **Count each cell once.** Counting on pop, as here, or on push both work, but not both. Marking
  on push guarantees a cell is pushed, and so popped, only once.
- **Reset `area` for each island**, and compare it with `best` once the island is finished.
- **A `seen` grid or sinking.** Writing `0` over visited land saves the `seen` grid but destroys
  the caller's map. Say which you chose.
- **Recursion depth.** The recursive version is neat (`1 +` the areas returned by the four
  neighbours), but it nests one call per cell along the path it follows, and on a solid or
  winding island that path covers everything: 2,500 calls on a 50 x 50 grid of land. Python's
  default limit is about 1,000, and Java and C++ in the browser manage a few thousand frames. The
  tests keep the islands that would make the recursion deep under 1,000 cells, so a recursive
  version passes here, but an explicit stack or a queue can't overflow. See
  [the call stack](#/algo/learn/complexity/the-call-stack).

## Complexity

- **Time: O(m · n).** The scan visits each cell once, and each land cell is pushed, popped and
  checks its four neighbours once.
- **Space: O(m · n)** for the `seen` grid, plus the stack, which can hold a large share of an
  island's cells at once.

On the 1,275-cell comb, that is about 1,300 pops instead of the brute force's 1.6 million.

## Pitfalls and variations

- **Returning `max([])`** when there is no land. Start `best` at 0.
- **Joining diagonal cells.** Only the four edge neighbours count.
- **Recursing before marking.** A recursive search must mark a cell before calling on its
  neighbours, or two neighbours call each other forever.
- **Counting islands instead of measuring them** is
  [Number of Islands](#/algo/problem/a218_number_of_islands): the same scan with `+= 1` per search.
- **Make the largest island by turning one water cell into land.** Label every island with an id
  and record each id's area. Then for each water cell, add 1 to the areas of the *distinct*
  islands around it (two of its neighbours can belong to the same island). One labelling pass and
  one pass over the water: O(m · n).
- **Island perimeter.** Count the edges between a land cell and water or the grid's border:
  4 per land cell, minus 2 for each pair of adjacent land cells.
- **Land arriving one cell at a time**, with the largest area wanted after each: keep a
  [union-find](#/algo/learn/data-structures/union-find) with a size per group, and join each new
  cell to its land neighbours.
