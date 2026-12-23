## Understand the problem

Every server forwards the message the moment it arrives, so the message reaches server `v` at the
earliest time any route from `k` allows: the length of the **shortest path** from `k` to `v`,
where a path's length is the sum of its link times. The whole network has the message when the
farthest server has it, so the answer is

```
max over all servers v of dist(k, v)     (or -1 if some dist is infinite)
```

In Example 1, server 2 hears first through the direct link at time 4, but the route 1 → 3 → 2 gets
there at 1 + 2 = 3, and 4 follows at 3 + 1 = 4. The distances are `[0, 3, 1, 4]` for servers 1 to
4, so the answer is 4.

Cases to settle before coding:

- **One server** (`n = 1`): it has the message at time 0.
- **Links are one-way.** `[3, 2, 1]` doesn't let 2 reach 3 (Example 3).
- **Unreachable servers** make the answer -1, even if every other server is reached quickly.
- **Zero-time links** are allowed; negative ones are not, which is what lets the fast algorithm
  work.
- **The route with fewer links can be slower**, so a plain BFS, which counts links, gives the
  wrong times.

## Brute force

**Bellman-Ford**: start with `dist[k] = 0` and everything else infinite, then go over every link
`u → v` and lower `dist[v]` to `dist[u] + w` when that is smaller. Repeat until a full pass changes
nothing:

```python
dist = [float("inf")] * (n + 1)
dist[k] = 0
for _ in range(n - 1):
    changed = False
    for u, v, w in times:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
            changed = True
    if not changed:
        break
```

After pass `i`, every shortest path that uses at most `i` links is final, so `n - 1` passes always
suffice. But one pass can do as little as move the message one link further: with a chain of
servers whose links are listed from the far end, it needs all `n - 1` passes. That is
**O(V · E)**, 2 × 10^8 link checks at the largest size.

A depth-first search that goes back into a server whenever it finds a faster way there is also
correct, and can be exponentially slow on graphs where every early route is slightly too long.

## The key insight: settle the servers in order of arrival

Think of the message spreading in real time. The first server to hear it after `k` must be at the
end of `k`'s quickest link; then the next one; and so on. **The unsettled server with the smallest
tentative time can't do any better**: any other route to it leaves the settled servers through some
unsettled server whose time is already at least as large, and the remaining links can't be
negative. So settle it, then use its links to improve its neighbours' tentative times.

A [min-heap](#/algo/learn/data-structures/heaps) hands out the smallest tentative time in
O(log n). Instead of updating an entry inside the heap when a better time turns up, push a new
`(time, server)` entry and leave the old one there; when an outdated entry is popped later, its time
is larger than the recorded best, and it is skipped. That is
[Dijkstra's algorithm](#/algo/learn/patterns/weighted-edges-dijkstra) with "lazy deletion".

Example 1, with `dist` listed for servers 1 to 4:

```array
label: heap
values: (0,1)
highlight: 0
caption: start: server 1 at time 0. dist = [0, inf, inf, inf]
---
label: heap
values: (1,3) (4,2)
highlight: 0
caption: pop (0,1): 2 can hear at 4, 3 at 1. dist = [0, 4, 1, inf]
---
label: heap
values: (3,2) (4,2)
highlight: 0
caption: pop (1,3), now final: via 3, server 2 hears at 3. dist = [0, 3, 1, inf]
---
label: heap
values: (4,2) (4,4)
highlight: 0
caption: pop (3,2), final: server 4 hears at 4. dist = [0, 3, 1, 4]
---
label: heap
values: (4,4)
highlight: 0
caption: pop (4,2): stale, since dist[2] is already 3. Skip it
---
label: heap
values: _
caption: pop (4,4): no links out. The last server hears at max(dist) = 4
```

Server 2 was pushed twice, first with the slower direct time. That is why a server is final when it
is **popped**, not when it is first pushed.

## The solution

```solution
```

**Why it is correct.** When `(d, u)` is popped and isn't stale, `d` is the smallest tentative time
of any unsettled server. Any route to `u` must leave the settled servers at some point, through a
link into an unsettled server `x`, and `x`'s tentative time is already at least `d`. The rest of
that route can only add time, since no link is negative. So no route beats `d`, and `u` is final.
Every server reachable from `k` is eventually pushed and popped, so the servers left at infinity
are exactly the unreachable ones.

What to watch for:

- **Skip stale entries** with `if d > dist[u]`. Without it the answer is still right, but every
  outdated entry re-scans its server's links.
- **Index from 1.** The servers are 1 to `n`, so the lists have `n + 1` slots and slot 0 is ignored
  when taking the maximum.
- **Infinity in the maximum** means some server never heard: return -1.

## Complexity

With V = `n` servers and E links:

- **Time: O(E log E)**, which is O(E log V) since E ≤ V². Each link can push at most one entry
  (when it improves a distance), so the heap holds at most E + 1 entries, and each push and pop
  costs O(log E). Building the adjacency lists is O(V + E).
- **Space: O(V + E)** for the lists, the distances and the heap.

## Another way: Dijkstra without a heap

Keep a "settled" flag per server and, at each step, scan all `n` servers for the unsettled one with
the smallest time. That is `n` scans of `n`: **O(V²)**, with no heap at all. For a dense graph,
where E is close to V², it is as fast as the heap version or faster. For a sparse one like the
tests here (thousands of servers, a few links each) the heap version wins, which is the usual
interview expectation.

## Pitfalls and variations

- **BFS with a `seen` set** finalizes server 2 at time 4 in Example 1. Weighted links need the
  heap.
- **Marking a server visited when it is pushed** is the same mistake: the first time pushed is not
  necessarily the best.
- **Negative link times** break Dijkstra (a settled server could later get cheaper). Bellman-Ford
  handles them, and its `n`-th pass detects a negative cycle.
- **At most `k` links** (*Cheapest Flights Within K Stops*): run Bellman-Ford for `k + 1` passes,
  each reading the previous pass's distances, or search over `(server, links used)` states.
- **The slowest link on the route instead of the sum** (*Path With Minimum Effort*,
  [Swim in Rising Water](#/algo/problem/a241_swim_in_rising_water)): the same heap, with
  `max(d, w)` in place of `d + w`.
- **Every pair of servers**: Dijkstra from each server, or Floyd-Warshall in O(V³) for small
  graphs.
- **The route itself**: record `parent[v] = u` whenever `dist[v]` improves, and walk back from the
  destination.
