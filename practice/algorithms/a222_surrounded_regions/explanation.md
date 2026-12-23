## Understand the problem

Read the board as a [graph](#/algo/learn/data-structures/graphs) whose nodes are the `"O"` cells,
each joined to the `"O"` cells above, below, left and right of it. A region is a connected
component. A region is captured exactly when **none** of its cells lies on the border, so the
whole question is, for each component: does it contain a border cell?

In Example 1 there are four regions. Two of them have a border cell, so they stay:

```grid
X X X X X
X O O X X
X X O X O
X O X X O
X X X O X
highlight: 2,4 3,4 4,3
dim: 1,1 1,2 2,2 3,1
caption: highlighted: regions with a border cell. Dimmed: surrounded, captured
```

Cases worth saying out loud:

- **One border cell saves the whole region**, however deep inside the rest of it reaches
  (Example 2).
- **Diagonal contact saves nothing.** Example 3's middle cell touches a border `"O"` only at a
  corner, so it is captured.
- **Boards one or two cells thick** have every cell on the border, so nothing is ever captured.
- **The result is the board itself**: change `board` in place.

## Brute force: ask every "O" whether it can escape

For each `"O"`, search its region ([DFS or BFS](#/algo/learn/patterns/graph-traversal)) and stop
as soon as the search reaches a border cell. If it never does, capture that cell. Decide every
cell on the original board and flip afterwards, so early flips don't change later searches.

It is correct, but each cell searches its whole region, and in a surrounded region no search ever
stops early. A region of `k` cells costs `k²` steps. A comb-shaped enclosed region of 4,851 cells,
which fits on a 100 x 100 board, costs over 23 million: **O((m · n)²)**.

One fix is to search each region only once, with a seen set: note whether that search touched the
border, and capture the whole region if it didn't. That is O(m · n) and a fine answer. There is a
shorter way to the same result.

## The key insight: search inwards from the border

Turn the question round, as in
[searching backwards from the goal](#/algo/learn/patterns/searching-backwards-from-the-goal).
Instead of asking each region whether it reaches the border, start **from the border** and find
everything it reaches. Those cells survive; every other `"O"` is captured.

```mermaid
flowchart LR
  A["every border O:<br/>mark S, push"] --> B["search: mark every O<br/>reachable as S"]
  B --> C["sweep the board"]
  C --> D["O becomes X:<br/>never reached"]:::bad
  C --> E["S becomes O:<br/>connected to the border"]:::good
```

Put every border `"O"` on one stack and run a single search from all of them, marking each `"O"`
it reaches with a third symbol, `"S"` for safe. Here it is on Example 2, where the only border
`"O"` is at the bottom:

```grid
X X X X X
X O X O X
X O X O X
X O O O X
X X X S X
highlight: 4,3
caption: seed: the only border O, (4, 3), is marked S
---
X X X X X
X O X S X
X O X S X
X O S S X
X X X S X
highlight: 1,3 2,3 3,2 3,3
caption: the search climbs the right arm and turns along the bottom
---
X X X X X
X S X S X
X S X S X
X S S S X
X X X S X
highlight: 1,1 2,1 3,1
caption: and up the left arm: every O of the region is S
```

Then one sweep finishes the job: an `"O"` that is still unmarked was never reached, so it becomes
`"X"`, and each `"S"` goes back to `"O"`. On Example 1:

```grid
X X X X X
X O O X X
X X O X S
X O X X S
X X X S X
highlight: 2,4 3,4 4,3
dim: 1,1 1,2 2,2 3,1
caption: after the search: border regions marked S, the rest still O
---
X X X X X
X X X X X
X X X X O
X X X X O
X X X O X
highlight: 2,4 3,4 4,3
caption: after the sweep: unmarked O become X, S become O again
```

## The solution

```solution
```

**Why it is correct.** The search starts at every border `"O"` and steps only between
edge-adjacent `"O"` cells, so it marks exactly the cells joined to some border cell by a path of
`"O"`s. Those are the cells of regions that contain a border cell. Every other `"O"` belongs to a
region with no border cell, which is the definition of surrounded, and the sweep captures it.

What to watch for:

- **Seed all four edges**, including the bottom row and the right column, and don't worry about
  the corners appearing twice: a cell is marked when first pushed, and marked cells are skipped.
- **Mark with a third symbol.** Flipping cells to `"X"` during the search would mix up "captured"
  and "never an O".
- **Use an explicit stack.** A recursive search from each border cell is the common version, but
  its depth is the length of the path it is following, and one region can wind through most of
  the board: thousands of nested calls on a 100 x 100 board. Python stops at about 1,000 by
  default, and Java and C++ in the browser manage a few thousand frames. The tests keep the
  regions that would make the recursion deep to a few hundred cells, so a recursive version
  passes here, but the stack version is the one that can't overflow.
- **A queue works equally well.** Only the order of the visits changes.

## Complexity

- **Time: O(m · n).** The seeding pass and the sweep each look at every cell once, and the search
  pushes each `"O"` at most once and checks its four neighbours.
- **Space: O(m · n)** for the stack in the worst case. The marks live on the board itself.

On the 4,851-cell enclosed comb, the search does nothing at all (no border `"O"`), and the sweep
captures every cell in one pass, instead of the brute force's 23 million steps.

## Pitfalls and variations

- **Saving cells that touch the border diagonally.** Only the four edge neighbours count.
- **Capturing while you search**, so that a later search sees a board already half changed.
- **Seeding from only two edges**, such as the top row and left column.
- **Boards with one row or column**, where every cell is on the border. Make sure nothing goes
  out of range.
- **Union-find instead of a search.** Join every border `"O"` to an extra "border" node, and every
  pair of neighbouring `"O"` cells to each other; capture each `"O"` not in the border node's
  group. See [union-find](#/algo/learn/data-structures/union-find).
- **The same flood from the border** counts the land cells that can't walk off the grid (Number
  of Enclaves) and counts the islands that don't touch the edge (Number of Closed Islands). It is
  also the trick behind [Pacific Atlantic Water Flow](#/algo/problem/a21_pacific_atlantic_water_flow).
- **Counting the regions** rather than changing them is
  [Number of Islands](#/algo/problem/a218_number_of_islands).
