## Understand the problem

Read the floor plan as a [graph](#/algo/learn/data-structures/graphs): every cell that isn't a
wall is a node, joined to the non-wall cells above, below, left and right of it. Every step costs
the same, so a room's distance to a gate is the length of a shortest path, and each room wants the
distance to its **nearest** gate, whichever gate that is.

Example 1, with `G` for a gate, `#` for a wall and the answer written into the rooms:

```grid
G 1 2 #
1 # 2 1
2 2 1 G
highlight: 0,0 2,3
dim: 0,3 1,1
caption: each room shows the steps to its nearest gate
```

The room at `(0, 2)` is two steps from the top-left gate and three from the bottom-right one, so
it gets 2. The room at `(2, 1)` is the other way round.

Cases worth saying out loud:

- **No gates at all**: nothing changes (Example 3).
- **Rooms no gate can reach** keep `INF` (Example 2's boxed-in corner).
- **Walls and gates keep their values.** Code that only skips walls overwrites gates.
- **The grid is the output.** The method fills `rooms` in place and returns nothing.

## Brute force: one search per room, or one per gate

Shortest paths in an unweighted grid call for
[breadth-first search](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths). The direct ways to
use it:

- **From each room**, search outwards until the first gate turns up. With few gates far away,
  each room's search covers most of the floor: O((m · n)²).
- **From each gate**, search the whole floor and keep the smaller distance in each room. That is
  O(G · m · n) for G gates. On a 75 x 75 floor with a gate on every border cell, it is 296
  searches of up to 5,625 rooms, about 1.7 million steps.

A common refinement of the second: let each gate's search continue only into rooms whose distance
it improves. On random floors that prunes a lot, but gates in a row are the bad case: taken in
reading order, each gate along the top edge is closer than all the gates before it to everything
on its right, so it rewrites a large part of the floor again.

Both waste work for the same reason. A room only cares about its nearest gate, but each search
serves one room or one gate.

## The key insight: one search from all the gates at once

Put **every gate** into the queue before the search starts, all at distance 0. Then run one
ordinary breadth-first search. It spreads from all the gates together in waves: first every room
one step from *some* gate, then every room two steps away, and so on. This is a **multi-source
BFS**.

Picture an extra node joined to every gate. A normal BFS from that node would reach the gates at
step 1 and each room at one more than its distance to the nearest gate. Starting with all the
gates in the queue is exactly that search, minus the extra node.

The waves on Example 1, with `.` for a room not reached yet:

```grid
G . . #
. # . .
. . . G
highlight: 0,0 2,3
dim: 0,3 1,1
caption: wave 0: both gates start in the queue
---
G 1 . #
1 # . 1
. . 1 G
highlight: 0,1 1,0 1,3 2,2
dim: 0,3 1,1
caption: wave 1: the rooms next to either gate get 1
---
G 1 2 #
1 # 2 1
2 2 1 G
highlight: 0,2 1,2 2,0 2,1
dim: 0,3 1,1
caption: wave 2: the rest get 2. Nothing is left to reach
```

The queue, cell by cell (row, column), front on the left:

```array
label: queue
values: 0,0 2,3
caption: start: every gate, distance 0
---
label: queue
values: 1,0 0,1 1,3 2,2
caption: both gates popped: their rooms are queued with distance 1
---
label: queue
values: 2,0 0,2 1,2 2,1
caption: the distance-1 rooms popped: their unreached neighbours get 2
---
label: queue
values: _
caption: the distance-2 rooms have no unreached neighbours: done
```

When `(2, 2)` is popped, its neighbour `(1, 2)` already holds 2, written a moment earlier from
`(1, 3)`. It is skipped: a room is final the first time any wave reaches it.

## The solution

```solution
```

**Why it is correct.** The queue always holds rooms of distance `d` followed by rooms of distance
`d + 1`, so rooms leave it in order of distance. Suppose a room's nearest gate is `k` steps away.
The room next to it on a shortest path is `k - 1` steps from that gate, so it leaves the queue
before any room of distance `k` or more, and it reaches our room first, writing `k`. No smaller
value is possible, because every value written is the length of a real path from some gate.
Rooms no gate can reach are never queued and keep `INF`.

What to watch for:

- **The grid is the visited set.** Checking `rooms[nr][nc] == INF` skips walls (`-1`), gates
  (`0`) and rooms already given a distance, all with one comparison.
- **Write the distance when you queue a room**, not when you pop it. Otherwise one room can be
  queued by several neighbours of the same wave.
- **Use a real queue.** `collections.deque` pops from the front in O(1); `list.pop(0)` shifts the
  whole list each time.
- **No step into a gate is ever needed.** A path through another gate is never shorter than the
  path from that gate itself.

## Complexity

- **Time: O(m · n).** Each room is written and queued at most once, and each queued cell checks
  four neighbours.
- **Space: O(m · n)** for the queue in the worst case (a wave can be long). The distances live in
  `rooms` itself, so there is no separate distance or visited grid.

On the 75 x 75 floor with gates all round, that is at most 5,625 cells queued, against 1.7 million
steps for one search per gate.

## Pitfalls and variations

- **One search per gate** works on small inputs and is the usual first answer. Say why a single
  multi-source search is better: every room is settled once, by whichever gate gets there first.
- **A depth-first search from each gate**, rewriting a room whenever it finds a shorter route, is
  correct but can rewrite the same rooms many times. Its recursion also follows a path as long as
  the floor is big (5,625 calls on an open 75 x 75 floor), which overflows the call stack in Java
  and C++ in the browser.
- **Overwriting gates**: a check of `!= -1` instead of `== INF` turns gates into rooms with a
  distance.
- **Returning a new grid** instead of filling `rooms`: the tests read `rooms` after the call.
- **The same multi-source search** answers
  [Rotting Oranges](#/algo/problem/a221_rotting_oranges) (all rotten oranges spread at once, and
  the answer is the last wave) and [01 Matrix](#/algo/problem/a224_zero_one_matrix) (the distance
  from every cell to its nearest 0). With one source and a target instead, it is
  [Nearest Exit from Entrance in Maze](#/algo/problem/a225_nearest_exit_from_entrance_in_maze).
- **Which gate is nearest?** Queue each cell with the gate it came from, and copy that label when
  a room is reached.
- **The total distance to *all* sources** (choose the room that minimises the walk to every
  building) can't merge the searches: it needs one BFS per source, summing the distances.
