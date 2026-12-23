## Understand the problem

Boarding a bus costs one, and riding it costs nothing more, however many stops you pass: once on
bus `i`, every stop of `routes[i]` is reachable. So the question is the length of the shortest
chain of buses `b1, b2, ..., bk` where `b1` stops at `source`, `bk` stops at `target`, and each
pair of consecutive buses shares a stop.

In Example 2, bus 0 is the only bus at stop 1. From its stops you can change to bus 1 (at 3) or
bus 3 (at 5), and bus 3 stops at 40, so two buses are enough. The chain 0, 1, 2 also arrives, but
uses three: the route with fewer *stops* isn't the point.

Cases worth settling before coding:

- **`source == target`**: 0 buses, even if no bus stops there.
- **No bus stops at `source`, or none at `target`** (and they differ): -1.
- **`source` and `target` on the same bus**: 1.
- **A stop served by many buses**, and very long routes: the totals allow one route of 100,000
  stops, or 500 routes of 200.
- Stop numbers go up to a million, but only the stops that appear matter, so key everything by a
  hash map.

## Brute force

The obvious graph has the **stops** as nodes, and an edge between every two stops on the same
route (one ride takes you between them). A
[BFS](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths) from `source` then counts buses
directly: each edge is one bus.

It is correct, but a route with `L` stops contributes `L · (L - 1) / 2` edges. One route of
100,000 stops is five billion edges. Even without building the edges, generating them on the fly
("for each stop in the queue, for each bus through it, for each stop of that bus") reads a route
once **per stop on it**: O(L²) per route, **O(Σ L²)** in all. On a single route of 14,000 stops
that is 196 million steps.

Even bus 0 of Example 2, with five stops, turns into ten edges, one per pair of its stops:

```mermaid
flowchart LR
  p1((1)) --- p2((2))
  p1 --- p3((3))
  p1 --- p4((4))
  p1 --- p5((5))
  p2 --- p3
  p2 --- p4
  p2 --- p5
  p3 --- p4
  p3 --- p5
  p4 --- p5
```

The same information fits in five links if the bus itself is a node, joined to each of its stops:

```mermaid
flowchart LR
  b0[bus 0]:::accent --- q1((1))
  b0 --- q2((2))
  b0 --- q3((3))
  b0 --- q4((4))
  b0 --- q5((5))
```

## The key insight: search over buses, not stops

The answer counts buses, so make the buses the nodes, as in the second picture. Bus `a` and bus
`b` are neighbours when they share a stop. Level 1 of the search is every bus through `source`;
level `k` is every bus first reachable with `k` rides; the answer is the first level that
contains a bus through `target`.

To find a bus's neighbours, build one map before searching: **stop → the buses that stop there**.
For Example 2:

| Stop | Buses |
|---|---|
| 1, 2, 4 | 0 |
| 3 | 0, 1 |
| 5 | 0, 3 |
| 30 | 1, 2 |
| 40 | 2, 3 |

The search, level by level:

```array
label: level 1
values: "bus 0"
caption: the buses at source 1. Bus 0's stops are 1 to 5: no 40 yet
---
label: level 2
values: "bus 1" "bus 3"
highlight: 1
caption: stop 3 adds bus 1 and stop 5 adds bus 3. Bus 3 stops at 40: 2 buses
```

Bus 2 would have joined level 3, through stop 30, but the search never gets that far.

One more trick keeps the search linear. When any bus reaches a stop for the first time, **every**
bus through that stop gets queued right then. Reading that stop's list a second time can only find
buses that are already taken, so delete the list once it has been read. Then each stop's list is
read at most once, and each route is scanned at most once (a bus is queued only once).

The deletion matters for busy stops. Picture a central station served by all 500 buses: every one
of them reaches it, and without the deletion each would read its 500-entry list again, 250,000
steps for one stop. With it, the list is read once, by the first bus to get there.

```mermaid
flowchart LR
  B["take a bus from the level"] --> S["for each of its stops"]
  S --> T{"stop == target?"}
  T -->|yes| R["return the level number"]:::good
  T -->|no| L["read the stop's bus list, then delete it"]
  L --> Q["queue each bus not taken yet"]:::accent
```

## The solution

```solution
```

**Why it is correct.** It is a BFS on the graph of buses, so a bus first appears on level `k`
exactly when the fewest rides that can put you on it is `k`. Deleting a stop's list never loses a
bus: when the list was read, every bus on it was queued, on this level or the next. And you can get
off at `target` on the first bus that stops there, so the first level holding such a bus is the
answer.

What to watch for:

- **`source == target` first.** Otherwise the search returns 1 when a bus serves the stop, or -1
  when none does.
- **Mark buses when they are queued**, as in any BFS, or a bus shared by many stops is queued many
  times.
- **Check for `target` while scanning a bus's stops**, and return the current level. Checking only
  when queueing a bus is off by one in one direction or the other.

## Complexity

With `S` the total number of stops over all routes (`S <= 10^5`) and `R` the number of routes:

- **Time: O(S + R).** Building the map reads every stop once. The search scans each route at most
  once and reads each stop's bus list at most once, and those lists hold `S` entries in total.
- **Space: O(S + R)** for the map, the taken flags and the levels.

## Another way: a graph of buses by set intersection

Turn each route into a set and join buses `a` and `b` when their sets intersect. That takes
`R² / 2` intersections, each up to the length of the shorter route: about O(R · S) in the worst
case, fine for 500 routes, and the BFS over the buses is then tiny. It is a reasonable first
answer, but it does work for pairs of buses that the search never needs, and it gets slower as the
number of routes grows. The stop → buses map does only the work the search uses.

## Pitfalls and variations

- **Counting stops instead of buses**: a plain BFS over neighbouring stops along each route
  answers "the fewest stops", a different question (Example 2).
- **Searching over stops with all-pairs edges**: correct and simple, but O(Σ L²), and a single long
  route ruins it.
- **Marking stops but not buses** lets the same bus be queued from each of its stops.
- **The route itself**: store each bus's parent bus when queueing it, and walk back from the bus
  that reached `target`.
- **The fewest buses to every stop**: run the same search without stopping early. A stop's answer is
  the level of the first bus that reaches it.
- **Buses with different fares**: [Dijkstra](#/algo/learn/patterns/weighted-edges-dijkstra) over
  buses, where boarding bus `b` costs its fare.
- **The 0-1 view**: put stops and buses in one graph. Stop → bus costs 1 (boarding) and
  bus → stop costs 0 (getting off). A deque-based 0-1 BFS on it gives the same answer and adapts to
  costs of 0 or 1 anywhere.
- **More shortest-path searches**: [Network Delay Time](#/algo/problem/a238_network_delay_time)
  (weighted edges, Dijkstra) and
  [Shortest Path in Binary Matrix](#/algo/problem/a35_shortest_path_in_binary_matrix) (BFS on a
  grid).
