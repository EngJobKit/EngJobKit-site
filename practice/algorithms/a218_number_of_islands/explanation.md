## Understand the problem

Read the grid as a [graph](#/algo/learn/data-structures/graphs): every land cell is a node, joined
to the land cells directly above, below, left and right of it. An island is a **connected
component** of that graph, and the question is how many components there are.

In Example 1 the nine land cells form five components. The cell in the middle, `(2, 2)`, sits
diagonally next to `(1, 3)`, but a corner is not an edge, so it is an island of its own:

```grid
A A 0 0 B
A 0 0 B B
0 0 C 0 0
D 0 0 0 E
highlight: 0,0 0,1 1,0 0,4 1,3 1,4 2,2 3,0 3,4
caption: Example 1 with each island lettered: A to E
```

Cases worth saying out loud before coding:

- **No land at all** gives 0, and a grid of only land is one island.
- **Corners don't join.** Example 3's five cells are five islands.
- **Water inside an island doesn't split it.** Example 2's ring is one island around a lake, and
  land inside that lake would be a second island.
- **Islands can be any shape**, including long winding ones that cross the whole grid. That
  matters for how deep a recursive search goes (see below).

## Brute force: search from every land cell

A direct approach: for every land cell, run a search
([DFS or BFS](#/algo/learn/patterns/graph-traversal)) that collects the whole island it belongs
to, and add that island, as a frozen set of cells, to a set of islands. The answer is the size of
the set.

It is correct, but it finds each island once per cell in it. An island of `k` cells is searched
`k` times at `k` steps each: `k²` work. When one island fills a 100 x 100 grid, that is 10,000
searches of 10,000 cells, 10^8 steps, plus the cost of hashing 10,000 frozen sets of 10,000 cells.
In general it is **O((m · n)²)**.

## The key insight: count an island once, then sink it

All those searches of the same island repeat each other. Search each island **once**: scan the
grid in reading order, and when you meet a land cell that no search has reached yet, it must be
the first cell of a new island. Count it, then flood the whole island and mark every cell, so the
scan skips them from then on.

```mermaid
flowchart LR
  S["next cell in reading order"] --> L{"unmarked land?"}
  L -- no --> S
  L -- yes --> C["islands += 1"]:::good
  C --> F["flood the island,<br/>marking every cell"]
  F --> S
```

On Example 1 (marked cells shown as their island's letter):

```grid
A A 0 0 1
A 0 0 1 1
0 0 1 0 0
1 0 0 0 1
highlight: 0,0 0,1 1,0
caption: (0, 0) is unmarked land: island 1. The flood marks its 3 cells
---
A A 0 0 B
A 0 0 B B
0 0 1 0 0
1 0 0 0 1
highlight: 0,4 1,3 1,4
caption: (0, 1) is marked, skip it. (0, 4) is new: island 2, 3 cells
---
A A 0 0 B
A 0 0 B B
0 0 C 0 0
D 0 0 0 E
highlight: 2,2 3,0 3,4
caption: (1, 3) and (1, 4) are marked. (2, 2), (3, 0), (3, 4): islands 3 to 5
```

The flood itself is a depth-first search with an explicit stack. Here it is on island B. A cell is
marked when it is **pushed**, so a cell next to two stacked cells is still pushed only once:

```array
label: stack
values: "(0, 4)"
caption: push (0, 4) and mark it
---
label: stack
values: "(1, 4)"
caption: pop (0, 4). Its only unmarked land neighbour is (1, 4): push, mark
---
label: stack
values: "(1, 3)"
caption: pop (1, 4). Push (1, 3). (0, 4) is already marked
---
label: stack
values: _
caption: pop (1, 3). No unmarked land is next to it: island B is done
```

Marking can be a separate `seen` set, or simply writing `"0"` over each land cell as it is
reached: "sinking" the island. Sunk land looks like water, so the scan passes over it.

## The solution

```solution
```

**Why it is correct.** The flood from a cell reaches exactly the cells of its island: it only
steps between edge-adjacent land cells, and it tries every such step from every cell it reaches.
So when the scan finds an unmarked land cell, no earlier flood touched its island (a flood would
have marked all of it), and the count goes up once per island. After the flood every cell of that
island is marked, so it is never counted again.

What to watch for:

- **Mark when you push, not when you pop.** Marking on pop still gives the right count, but a cell
  with several stacked neighbours is pushed several times.
- **Sinking changes the caller's grid.** That is fine here, but say it in an interview, and offer a
  `seen` set (or a copy of the grid) if the caller needs the map afterwards.
- **An explicit stack instead of recursion.** A recursive DFS is the shortest code, but its depth
  is the length of the path it is following, and on a winding or solid island that path can visit
  every cell: 10,000 nested calls on a 100 x 100 grid of land. Python's default recursion limit
  is about 1,000, and Java and C++ running in the browser manage only a few thousand frames. The
  tests here keep islands that would make the recursion deep under 1,000 cells, so a recursive
  version passes, but the explicit stack is the version that never fails.
  See [the call stack](#/algo/learn/complexity/the-call-stack).
- **A queue works just as well.** Breadth-first search visits the island in rings instead of
  along a path; either one marks every cell exactly once.

## Complexity

- **Time: O(m · n).** The scan looks at each cell once, and each land cell is pushed and popped
  once and checks its four neighbours once.
- **Space: O(m · n)** in the worst case, for the stack: on a grid that is all land, many cells can
  be waiting on it at once. Sinking needs no `seen` set; with one, add O(m · n).

There is no time-limited test: any approach that searches each island once is O(m · n), and an
interviewer expects exactly that. The brute force above is O((m · n)²), and the step from it to
"count, then sink" is the point of the question.

## Pitfalls and variations

- **Joining diagonal cells.** Only the four edge neighbours count. Example 3 has five islands, not
  one.
- **Comparing with the number 1.** The cells are strings, so `grid[r][c] == 1` is never true in
  Python and the answer is always 0. Java and C++ need `.equals("1")` and `== "1"` on strings.
- **Forgetting the bounds check** before reading a neighbour, or letting a negative index wrap
  round to the other side of the grid in Python.
- **Union-find instead of a search.** Give every land cell its own group and join each pair of
  neighbouring land cells; the number of groups left is the answer. It is the better tool when
  land arrives one cell at a time and you must report the count after each addition (Number of
  Islands II): one union per new cell instead of a fresh scan. See
  [union-find](#/algo/learn/data-structures/union-find).
- **The size of each island** instead of the count is
  [Max Area of Island](#/algo/problem/a219_max_area_of_island). Changing one connected region is
  [Flood Fill](#/algo/problem/a223_flood_fill), and keeping only the regions that touch the edge is
  [Surrounded Regions](#/algo/problem/a222_surrounded_regions).
- **Distinct island shapes.** Record each flood's moves relative to its first cell (or the sorted
  offsets of its cells) and count the distinct records.
- **Grids too big for memory**, arriving one row at a time: keep union-find labels for two rows at
  once, joining each new row to the one above.
