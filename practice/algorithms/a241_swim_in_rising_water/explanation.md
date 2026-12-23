## Understand the problem

At time `t` the squares you can stand on are exactly those with elevation at most `t`, and you can
swim anywhere within the group of them that holds `(0, 0)`. So you reach the corner at time `t`
exactly when some route from `(0, 0)` to `(n - 1, n - 1)` has **no square higher than `t`**. Call
a route's highest square its *height*. The answer is the lowest height of any route: a "minimax"
path, the route whose worst point is as good as possible.

In Example 3 every route must cross row 1, and the lowest square there is 9; the route through it
has nothing higher than 9 on either side. For every square, the earliest time you can stand on it
looks like this:

```grid
0 1 2 3
14 15 9 13
9 9 9 9
10 11 12 9
highlight: 1,2 3,3
caption: the earliest time each square can be reached: past the wall, nothing is before 9
```

Cases worth noting:

- **The answer is at least `grid[0][0]` and at least `grid[n - 1][n - 1]`**: you must stand on
  both. If the start is high, you wait for it to flood before going anywhere.
- **`n = 1`**: the only square is 0, so the answer is 0.
- **The length of the route doesn't matter**, only its highest square: a long detour through low
  squares beats a short route over one high square.
- The answer is one of the elevations, so it lies between 0 and `n² - 1`.

## Brute force

Let the water rise one step at a time. At each time `t`, from `max(grid[0][0], grid[n-1][n-1])`
upwards, run a search over the squares with elevation at most `t`, and stop at the first `t` where
the corner is reachable:

```python
def swimInWater(self, grid: list[list[int]]) -> int:
    n = len(grid)
    t = max(grid[0][0], grid[n - 1][n - 1])
    while True:
        seen, stack = {(0, 0)}, [(0, 0)]
        while stack:
            r, c = stack.pop()
            if (r, c) == (n - 1, n - 1):
                return t
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] <= t:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        t += 1
```

Each search is O(n²), and up to `n²` values of `t` may be tried: **O(n⁴)**, 100 million square
visits on a 100 x 100 grid. It is slowest when the half of the valley around the start floods
early and a wall of high squares keeps the corner out of reach for thousands of steps: every one of
those searches walks the whole flooded half again.

## The key insight, first version: binary search on the time

Reachability only improves as the water rises: if the corner is reachable at time `t`, it is
reachable at every later time. A yes/no question that flips once is exactly what
[binary search on the answer](#/algo/learn/patterns/binary-search-on-the-answer) needs. Search `t`
between `max(grid[0][0], grid[n-1][n-1])` and `n² - 1`, and answer each "reachable at `t`?" with one
BFS. That is about `log₂(10^4) ≈ 14` searches instead of up to 10,000: **O(n² log n)**. This is a
perfectly good interview answer, and the tests accept it.

## The key insight, second version: Dijkstra with `max` instead of `+`

Instead of guessing `t`, let the water rise only as far as it must. Keep the squares on the edge
of the region you can reach in a [min-heap](#/algo/learn/data-structures/heaps), keyed by the
earliest time you could stand on each, and always expand the one that floods first. Entering a
square of elevation `e` when you got next to it at time `T` costs `max(T, e)`: you wait until it
is under water, or go straight in if it already is.

This is [Dijkstra's algorithm](#/algo/learn/patterns/weighted-edges-dijkstra), the same one as in
[Network Delay Time](#/algo/problem/a238_network_delay_time), with `max(T, e)` in place of `T + w`.
It still works because `max` never makes a route cheaper as it gets longer, just as adding a
non-negative time never does.

Example 2, with the squares already expanded highlighted, and the heap's times in the captions:

```grid
0 7 6
1 8 5
2 3 4
highlight: 0,0
caption: pop (0,0) at time 0: push its neighbours 7 and 1. Heap: 1 7
---
0 7 6
1 8 5
2 3 4
highlight: 0,0 1,0
caption: pop 1: push 8 and 2. Heap: 2 7 8
---
0 7 6
1 8 5
2 3 4
highlight: 0,0 1,0 2,0
caption: pop 2: push 3. Heap: 3 7 8
---
0 7 6
1 8 5
2 3 4
highlight: 0,0 1,0 2,0 2,1
caption: pop 3: push the corner at max(3, 4) = 4. Heap: 4 7 8
---
0 7 6
1 8 5
2 3 4
path: 0,0 1,0 2,0 2,1 2,2
caption: pop the corner at time 4: the answer
```

The 7 and 8 were never needed: the water reached the corner before it reached them. In Example 3
the `max` matters: once the 9 is crossed, the squares 7, 8 and 4 behind it are all pushed with time
9, because you can't be there before the wall floods.

## The solution

```solution
```

**Why it is correct.** The times popped from the heap never decrease, because a square's time is
`max(T, e)` for a popped time `T`, which is at least `T`. When a square is popped, its time is the
lowest height of any route to it: any other route has to leave the expanded region through some
square on the heap, whose time is already at least as large, and the `max` can only grow from
there. So the corner's time when popped is the answer.

What to watch for:

- **Marking a square when it is pushed is safe here**, unlike in ordinary Dijkstra. The cost of
  entering a square depends only on the square and on the time of the neighbour it is entered from.
  Neighbours are popped in order of time, so the first push of a square already has its smallest
  time.
- **The start costs its own elevation**: push `(grid[0][0], 0, 0)`, not `(0, 0, 0)`.
- **Return when the corner is popped**, not when it is pushed. Pushing records a time that is
  final here, but returning at the pop works for every Dijkstra variant.

## Complexity

- **Time: O(n² log n).** Each of the `n²` squares is pushed and popped once, and the heap never
  holds more than `n²` entries, so each operation costs O(log n²) = O(log n).
- **Space: O(n²)** for the `seen` grid and the heap.

The binary search version is O(n² log n) too: 14 or so BFS passes of O(n²) each.

## Another way: union-find in order of elevation

Flood the squares one at a time, in order of elevation. Because the elevations are exactly `0` to
`n² - 1`, record where each value sits and visit them in order, no sort needed. When square `v`
floods, [union](#/algo/learn/data-structures/union-find) it with each neighbour that is already
under water. The first elevation after which `(0, 0)` and `(n - 1, n - 1)` share a root is the
answer. That is O(n² · α(n²)), the fastest of the three, and the same idea as Kruskal's minimum
spanning tree: the minimax route between two squares always runs along a minimum spanning tree.

## Pitfalls and variations

- **Summing the elevations** answers a different question (the cheapest total climb). The cost of
  a route is its maximum.
- **BFS by number of steps** finds the shortest route, which may have to cross a high square.
- **Forgetting the end square**: the corner's own elevation counts, as in Example 2.
- **Path With Minimum Effort**: the cost is the largest height difference between consecutive
  squares, a weight on each edge instead of each square. Same Dijkstra with `max`, but there a
  square must be marked when popped, not pushed.
- **The route whose lowest square is highest** (*Path With Maximum Minimum Value*): a max-heap,
  with `min` in place of `max`.
- **Heights that repeat, or that go beyond `n² - 1`**: Dijkstra and the binary search work
  unchanged; the union-find version needs a sort first.
- **The last day you can still walk across** (*Last Day Where You Can Still Cross*): binary search
  on the day, or union-find adding the cells in reverse order.
