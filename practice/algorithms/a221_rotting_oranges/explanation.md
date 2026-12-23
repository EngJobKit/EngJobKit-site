## Understand the problem

Read the crate as a [graph](#/algo/learn/data-structures/graphs): each orange is a node, joined to
the oranges directly above, below, left and right of it. Empty cells are gaps the rot can't cross.
The rot moves one step per minute along every edge at once, so the minute a fresh orange turns
rotten is its distance, in steps through oranges, from the **nearest** orange that was rotten at
the start. The answer is the largest of those distances, or `-1` if some fresh orange has no path
to any rotten one.

"At the same time" matters. In Example 2 both ends spread together:

```array
values: 2 1 1 1 2
highlight: 0 4
caption: minute 0: rotten at both ends
---
values: 2 2 1 2 2
highlight: 1 3
caption: minute 1: both neighbours of a rotten orange turn
---
values: 2 2 2 2 2
highlight: 2
caption: minute 2: the middle one turns. Answer: 2
```

Following one rotten orange at a time would wrongly take 4 minutes to reach the far end.

Cases worth saying out loud:

- **No fresh oranges**: the answer is 0, even with no rotten ones either.
- **Fresh oranges but no rotten ones**: `-1`.
- **A fresh orange walled off by empty cells**, or touching rotten ones only at a corner: `-1`
  (Example 3).
- **One crate can need many minutes**: a line of oranges that winds back and forth rots one
  orange per minute.

## Brute force: simulate the minutes

Do exactly what the statement says. Each minute, scan the whole grid, collect every fresh orange
that has a rotten neighbour, then rot them all. Stop when a minute changes nothing, and return
`-1` if a fresh orange is left.

Collect first and rot after the scan. Rotting oranges during the scan lets the rot run along a
row several cells in a single minute, since the scan meets the orange it has just rotted.

Each minute costs a scan of all `m · n` cells, and the number of minutes can be close to the
number of oranges. A line of 800 oranges winding through a 100 x 100 crate takes 799 minutes, each
scanning 10,000 cells: about 8 million cell checks. In general **O((m · n)²)**. Searching from
each fresh orange to its nearest rotten one is no better: on that line it is about
800 × 800 / 2 = 320,000 steps.

## The key insight: one breadth-first search from all the rotten oranges

Each minute, only the oranges that rotted in the *previous* minute can spread the rot to anything
new; older rotten oranges have already infected all their neighbours. So keep just that
**wave**, and build the next wave from its fresh neighbours. That is a
[breadth-first search by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths), started
from every rotten orange at once (a **multi-source BFS**), where each level is one minute.

Keep a count of fresh oranges and subtract one whenever an orange rots. Then you never rescan the
grid to see whether you're done, and a count above zero at the end means `-1`.

The waves on Example 1, with each orange's cell as (row, column):

```array
label: wave 0
values: 0,3
caption: the oranges rotten at the start. fresh = 7
---
label: wave 1
values: 1,3
caption: minute 1. fresh = 6
---
label: wave 2
values: 1,2
caption: minute 2. fresh = 5
---
label: wave 3
values: 1,1
caption: minute 3: the rot turns the corner both ways. fresh = 4
---
label: wave 4
values: 0,1 2,1
caption: minute 4. fresh = 2
---
label: wave 5
values: 0,0 2,0
caption: minute 5: fresh = 0, so the answer is 5
```

```grid
5 4 _ 0
_ 3 2 1
5 4 _ _
path: 0,3 1,3 1,2 1,1 2,1 2,0
caption: each orange's minute is its distance from the starting rot
```

Every orange joins exactly one wave, the first one that reaches it, so the whole search touches
each orange once.

## The solution

```solution
```

**Why it is correct.** Wave `k` holds exactly the oranges whose distance from the nearest
starting rotten orange is `k`. Wave 0 is the starting set. An orange at distance `k + 1` has a
neighbour at distance `k`, which is in wave `k`, so it joins wave `k + 1` unless it is already
rotten, which would mean a smaller distance. And everything added to wave `k + 1` is a neighbour
of wave `k`, so its distance is at most `k + 1`. So the minute counter equals the time the
simulation would take, and any fresh orange never added to a wave is unreachable.

What to watch for:

- **Count only minutes that rot something.** The loop runs while there is a wave *and* fresh
  oranges remain. When the last fresh orange rots, the loop stops right after counting that
  minute; it doesn't spend an extra minute discovering that the next wave is empty. With no fresh
  oranges at all it never runs, so the answer is 0.
- **Rot an orange when it joins the next wave**, not when that wave is processed. Two rotten
  oranges of the same wave may share a fresh neighbour; marking it at once keeps it from joining
  twice and being subtracted from `fresh` twice.
- **A deque with times works too.** Queue `(r, c, minute)` and take the largest minute seen. The
  wave lists here make the minute boundaries explicit.
- **It changes the caller's grid.** Copy it first if the caller needs the original.

## Complexity

- **Time: O(m · n).** One scan to count and collect the starting rot, then each orange is added
  to a wave once and checks its four neighbours once.
- **Space: O(m · n)** for the waves in the worst case. A wave is the front of the rot, which can
  hold a large share of the oranges in an open crate.

On the 800-orange line that is one scan of 10,000 cells and 800 additions, instead of 8 million
cell checks.

## Pitfalls and variations

- **Rotting during the scan** in a simulation, which spreads too far per minute.
- **Off by one.** Counting a final wave that rots nothing, or returning 1 for a crate with no
  fresh oranges.
- **Deciding `-1` from the last wave** instead of from the fresh count. The last wave is empty
  every time; what matters is whether fresh oranges remain.
- **A recursive search from each rotten orange**, rewriting an orange's minute whenever a faster
  route turns up. It is correct, but it can revisit oranges many times, and on a long line its
  recursion is as deep as the line is long: about 800 calls on the longest line in these tests,
  and many thousands on bigger crates, past the few thousand frames Java and C++ get in the
  browser.
- **The same search** gives every room's distance to its nearest gate in
  [Walls and Gates](#/algo/problem/a220_walls_and_gates) and every cell's distance to its nearest
  0 in [01 Matrix](#/algo/problem/a224_zero_one_matrix). Here we need only the largest distance.
- **Rot spreading diagonally** means checking 8 neighbours instead of 4.
- **Oranges that take different times to rot** make the edges weighted: use Dijkstra's algorithm
  with a heap, as in [weighted edges](#/algo/learn/patterns/weighted-edges-dijkstra).
- **Fire spreading through a maze while a person escapes** runs one multi-source BFS for the fire
  first, then a BFS for the person that may enter a cell only before the fire does.
