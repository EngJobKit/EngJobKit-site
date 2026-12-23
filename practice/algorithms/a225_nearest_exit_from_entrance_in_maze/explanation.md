## Understand the problem

Read the maze as a [graph](#/algo/learn/data-structures/graphs): every empty cell is a node,
joined to the empty cells above, below, left and right of it. Every step costs the same, so we
want the shortest path, in steps, from the entrance to **any** empty border cell other than the
entrance itself.

In Example 1 there are two exits, and the answer is the closer one:

```grid
+ 4 + + +
+ 3 2 1 +
+ + + S +
+ 3 2 1 2
+ + + + +
highlight: 0,1 3,4
caption: steps from the entrance S: the exits are 4 and 2 steps away
```

Cases worth saying out loud:

- **The entrance doesn't count**, even on the border (Example 2). A one-cell maze is `-1`.
- **An exit is a cell, not a step off the grid.** Reaching the border cell is the last step.
- **In a single row or column**, every cell is on the border, so any empty neighbour of the
  entrance is an exit one step away.
- **Walls can shut every exit off**: `-1` (Example 3).

## Brute force: depth-first search

A depth-first search from the entrance finds *an* exit, but not necessarily the nearest: it
follows one direction as far as it can before trying another. To be sure of the shortest path it
must keep going after the first success: try every path (exponential), or keep each cell's best
distance so far and go back into a cell whenever a shorter route to it turns up. The second is
correct, but on an open floor it keeps finding slightly shorter routes and redoing all the cells
beyond them. On an open 100 x 100 maze that takes seconds, against a couple of milliseconds for
the search below.

Searching from each exit towards the entrance is also correct, and also slow: one search per
exit, and a 100 x 100 maze can have nearly 400 exits.

## The key insight: breadth-first search, stopping at the first exit

[Breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) visits cells in
order of distance from the entrance: first every cell one step away, then every cell two steps
away, and so on. So the first exit it reaches is a nearest one, and the search can stop there,
without looking at the rest of the maze.

Process it one level at a time, so the step count is simply the number of levels. On Example 1:

```grid
+ . + + +
+ . . 1 +
+ + + S +
+ . . 1 .
+ + + + +
highlight: 1,3 3,3
caption: level 1: (1, 3) and (3, 3). Neither is on the border
---
+ . + + +
+ . 2 1 +
+ + + S +
+ . . 1 2
+ + + + +
highlight: 3,4
caption: level 2: from (1, 3), (1, 2); from (3, 3), (3, 4), an exit. Return 2
```

The search stops the moment it discovers `(3, 4)`. It never reaches the top exit, or `(3, 2)`.

The entrance must not count as an exit. The simplest way is to mark it seen **before** the search
starts: the search only ever checks cells it discovers, and it can never discover the entrance.
On Example 2, where the entrance is on the left edge:

```array
label: level
values: 1,0
caption: level 0: the entrance, marked seen at the start
---
label: level
values: 1,1
caption: level 1: (1, 1) is not on the border
---
label: level
values: 1,2
caption: level 2
---
label: level
values: 2,2
caption: level 3
---
label: level
values: 3,2
highlight: 0
caption: level 4: (3, 2) is on the bottom edge. Return 4
```

## The solution

```solution
```

**Why it is correct.** Level `k` holds exactly the cells whose shortest path from the entrance has
`k` steps: each cell joins the first level that discovers it, and a cell `k + 1` steps away is
next to a cell `k` steps away, which is on level `k`. The search checks each cell for being an
exit when it is discovered, at its true distance, and levels are processed in increasing order,
so the first exit found is a nearest one. If the levels run out, no exit is reachable.

What to watch for:

- **Mark the entrance seen before starting**, so a border entrance is never reported as the exit.
- **Check for an exit when a cell is discovered**, not when it is processed. Both give the right
  answer if the steps are counted carefully, but checking on discovery stops a whole level sooner,
  and it never has to ask whether the cell is the entrance.
- **Mark cells seen when they are queued.** Two cells of one level can share a neighbour.
- **A separate `seen` grid** leaves the maze untouched. Writing `"+"` into visited cells works
  too, but it changes the caller's maze; say so if you do it.
- **No recursion** is needed, so the size of the maze can't overflow the call stack.

## Complexity

- **Time: O(m · n).** Each empty cell is queued at most once and checks four neighbours. The early
  return often stops much sooner.
- **Space: O(m · n)** for the `seen` grid and the levels.

## Pitfalls and variations

- **Counting the entrance as an exit**, the trap this problem is built around.
- **Depth-first search** for a shortest path: it finds a path, not the shortest one.
- **Off by one.** Counting the step "off the grid", or counting cells instead of steps (compare
  [Shortest Path in Binary Matrix](#/algo/problem/a35_shortest_path_in_binary_matrix), which
  counts cells and allows diagonal moves).
- **Returning the path itself.** Record each cell's parent when it is discovered, and walk back
  from the exit to the entrance.
- **The distance from every cell to its nearest exit** turns the search round: start from all the
  exits at once, as in [Walls and Gates](#/algo/problem/a220_walls_and_gates).
- **Keys and doors** in the maze make the state a cell *plus* the keys held, and the same BFS runs
  over those states.
- **Spreading fire** that blocks cells as it goes: run a multi-source BFS for the fire first (as
  in [Rotting Oranges](#/algo/problem/a221_rotting_oranges)), then let the person enter a cell
  only before the fire reaches it.
