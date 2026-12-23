## Understand the problem

Every cell needs the number of steps to its **nearest** 0, where a step moves to an edge
neighbour and any cell may be crossed. There are no walls, so the distance between two cells is
simply `|r1 - r2| + |c1 - c2|` (the Manhattan distance). The hard part is that each cell's
nearest 0 is a different one.

In Example 2, the two 0s split the matrix between them:

```grid
0 1 2 1
1 2 1 0
highlight: 0,0 1,3
caption: the 0s at (0, 0) and (1, 3); every other cell takes the nearer one
```

The cell at `(0, 3)` is 3 steps from the 0 in its own row but 1 step from the 0 below it, so its
answer is 1.

Cases worth saying out loud:

- **Every cell a 0**: every distance is 0.
- **A single 0**: each answer is the Manhattan distance to it, up to `m + n - 2` from the far
  corner.
- **There is always at least one 0**, so every cell has an answer.
- **Return a matrix of distances.** Building a new one leaves `mat` untouched.

## Brute force: search from every 1

For each cell holding 1, run a
[breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) outwards until it
meets a 0. It is correct, but with the 0s far away, each search covers a large part of the
matrix. With a single 0 in the corner of a 100 x 100 matrix, the cells near the opposite corner
each search almost all 10,000 cells: **O((m · n)²)** in all.

Comparing each 1 with every 0 by Manhattan distance is no better when there are many of both:
with the top ten rows of a 100 x 100 matrix all 0s, it is 9,000 × 1,000 = 9 million pairs.

## The key insight: one search from all the 0s

The searches from different 1s all look for the same thing, a 0. So
[turn the search around](#/algo/learn/approach/brute-force-first): start from the 0s instead.
Put **every 0** in the queue at distance 0 and run a single breadth-first search. It spreads from
all the 0s at once in waves: first every cell one step from *some* 0, then every cell two steps
away, and so on. The first wave to reach a cell gives its distance to the nearest 0.

The waves on Example 2, with `.` for a cell not reached yet:

```grid
0 . . .
. . . 0
highlight: 0,0 1,3
caption: wave 0: both 0s are in the queue, at distance 0
---
0 1 . 1
1 . 1 0
highlight: 0,1 0,3 1,0 1,2
caption: wave 1: the cells next to either 0
---
0 1 2 1
1 2 1 0
highlight: 0,2 1,1
caption: wave 2: the last two cells. Every cell is reached once
```

A distance grid filled with -1 doubles as the visited set: a cell still holding -1 hasn't been
reached, and the moment it is, its distance is final.

## Another way: dynamic programming in two passes

Because there are no walls, a shortest path from a cell to its nearest 0 can always be taken as a
staircase: vertical steps one way and horizontal steps one way. That allows a
[table filled in two passes](#/algo/learn/dynamic-programming/two-sequences-and-grids), with no
queue:

**Pass 1**, top-left to bottom-right: each 1 becomes `1 + min(up, left)`. That finds the nearest
0 above and to the left.

**Pass 2**, bottom-right to top-left: each cell becomes the smaller of itself and
`1 + min(down, right)`. That adds the 0s below and to the right, and, combined with pass 1, the
other two directions too: a 0 above and to the right is carried down its column by pass 1, then
left along the row by pass 2.

On Example 2:

```grid
0 1 2 3
1 2 3 0
highlight: 0,3 1,2
caption: after pass 1: (0, 3) and (1, 2) can't see the 0 at (1, 3) yet
---
0 1 2 1
1 2 1 0
highlight: 0,3 1,2
caption: after pass 2: the 0 below and to the right fixes them
```

Both ways are O(m · n). Breadth-first search is the one that still works when the grid has walls,
as in [Walls and Gates](#/algo/problem/a220_walls_and_gates); the two passes rely on the open
grid.

## The solution

```solution
```

**Why it is correct.** The queue holds cells of distance `d` followed by cells of distance
`d + 1`, so cells leave it in order of distance. A cell whose nearest 0 is `k` steps away has a
neighbour on that shortest path at distance `k - 1`. That neighbour leaves the queue before any
cell at distance `k` or more, so it reaches the cell first and sets `k`. Nothing smaller is
possible, since every value set is the length of a real path from a 0.

What to watch for:

- **Set the distance when a cell is queued**, not when it is popped, so no cell is queued twice.
- **Mark unreached cells with -1 (or infinity)**, not with their 1. Writing distances into `mat`
  in place works only if the 1s are first changed to something that can't be mistaken for a
  distance of 1.
- **Use `collections.deque`.** `list.pop(0)` shifts the whole list on every pop.

## Complexity

- **Time: O(m · n).** Each cell is queued once and checks four neighbours. The two-pass version
  does two sweeps of four checks each.
- **Space: O(m · n)** for the distance grid and the queue. The two-pass version needs only the
  grid it fills.

On a 100 x 100 matrix that is 10,000 cells queued, against tens of millions of steps for one
search per 1.

## Pitfalls and variations

- **Relaxing the whole matrix pass after pass**, top-left to bottom-right, until nothing changes.
  Each pass carries a distance down and right across the whole matrix, but only one cell up or
  left, so a single 0 in the bottom-right corner needs about `m + n` passes: O((m + n) · m · n).
  Alternating the direction of the passes is what turns this into the two-pass method above.
- **A search per 1**, or a comparison of every 1 with every 0 (see the brute force).
- **The farthest any cell is from a 0** (As Far from Land as Possible) is the same search: report
  the last wave.
- **With walls**, the same multi-source search gives the distances, but Manhattan distance and
  the two-pass trick no longer apply: see
  [Walls and Gates](#/algo/problem/a220_walls_and_gates).
- **Spreading over time** from many sources at once is
  [Rotting Oranges](#/algo/problem/a221_rotting_oranges).
- **Diagonal moves allowed**: check 8 neighbours. With no walls the distance becomes
  `max(|dr|, |dc|)`.
