## Understand the problem

The cities are the nodes of a directed [graph](#/algo/learn/data-structures/graphs) and each flight
is an arrow weighted by its price. We want the cheapest path from `src` to `dst` that uses at most
`k + 1` arrows (`k` stops in between).

Without the limit this would be an ordinary cheapest-path problem. The limit is what changes it.
Here are all the trips from 0 to 3 in the examples:

| Trip | Flights | Stops | Price |
|---|---|---|---|
| 0 → 3 | 1 | 0 | 200 |
| 0 → 1 → 3 | 2 | 1 | 100 |
| 0 → 2 → 1 → 3 | 3 | 2 | 80 |

Fewer stops cost more. With `k = 0` the answer is 200, with `k = 1` it is 100, and only with
`k >= 2` is it the overall cheapest, 80. So the answer depends on both the price and the number of
flights, and a method that tracks only the price will fail.

Things to clarify:

- **No trip at all** (no flight reaches `dst`, or only with too many stops): return `-1`.
- **Loops.** Flights can go round in circles, but every price is positive, so going round a loop
  only costs more and uses up stops. The best trip never visits a city twice.
- **`k` can be larger than needed.** Then the answer is simply the cheapest path.

## Brute force

Search every trip: a [depth-first search](#/algo/learn/patterns/graph-traversal) from `src` that
follows flights, never revisits a city on the current trip, stops after `k + 1` flights, and keeps
the cheapest price that reaches `dst`.

The number of trips explodes. Picture `src`, then layers of 6 cities where each city flies to all
6 cities of the next layer, then `dst`. Through 9 layers there are 6^9, about 10 million trips. A
common patch is to abandon a trip as soon as it costs as much as the best one found, but when all
prices are similar, a half-built trip is always cheaper than a whole one and almost nothing is cut.
And when `dst` is out of reach, there is no best price to compare with at all. The search is
**exponential** in `k`, and the time-limited tests are built from such layers.

## The key insight: count the flights, not just the price

**Why plain Dijkstra fails.** [Dijkstra's algorithm](#/algo/learn/patterns/weighted-edges-dijkstra)
settles each city once, at its cheapest price, whatever that price cost in flights. Take `k = 1`
here:

```mermaid
flowchart LR
  c0((0)) -->|1| c1((1))
  c1 -->|1| c2((2)):::warn
  c0 -->|5| c2
  c2 -->|1| c3((3))
```

Ignoring the limit, Dijkstra finds 0 → 1 → 2 → 3 for 3, which makes two stops. Counting the stops
but still settling each city once is no better: Dijkstra reaches city 2 for 2 through city 1 and
settles it there, and from 2 the flight to 3 would be a second stop. The trip 0 → 2 → 3 for 6, with
one stop, needs city 2 at the higher price 5 but with one flight fewer, and that option has already
been thrown away. A cheaper price that used more flights doesn't make a dearer one with fewer
flights useless.

**So make the number of flights part of the question.** Let `cost[c]` be the cheapest price to
reach city `c` using **at most `t` flights**. For `t = 0`, only `src` is reachable, at price 0. To
go from `t` to `t + 1` flights, either the trip to `b` didn't need the extra flight, or its last
flight is some `a → b`:

```
cost_next[b] = min(cost[b], min over flights a -> b of cost[a] + price)
```

Do that `k + 1` times and `cost[dst]` is the answer. This is a
[bottom-up table](#/algo/learn/dynamic-programming/bottom-up-tables) with one row per flight count,
and also the classic Bellman-Ford algorithm, stopped after `k + 1` rounds instead of `n - 1`.

The rows for the examples, one per round. Each row is computed from the one above:

```grid
collabels: 0 1 2 3
rowlabels: t=0 t=1 t=2 t=3
0 ∞ ∞ ∞
0 50 20 200
0 30 20 100
0 30 20 80
highlight: 1,3 2,3 3,3
caption: cost[3] after k + 1 rounds: 200 for k = 0, 100 for k = 1, 80 for k = 2
```

In row 2, city 1 drops to 30 (0 → 2 → 1) and city 3 to 100 (0 → 1 → 3, using row 1's price 50 for
city 1). Only in row 3 can city 3 use the cheaper price of city 1, and get 80. A fourth round
changes nothing, so the solution stops early.

**Each round must read the previous row.** Updating the array in place lets one round chain
flights. With the flights `0 → 1`, `1 → 2`, `2 → 3`, `0 → 3` (prices 1, 1, 1 and 100) and `k = 1`:

```array
label: in place
values: 0 1 2 3
caption: round 1, in place: 1 -> 2 uses the price of 1 just written. cost[3] = 3
---
label: with a copy
values: 0 1 ∞ 100
caption: round 1, reading the old row: only one flight from src
---
label: with a copy
values: 0 1 2 100
caption: round 2: the answer for k = 1 is 100, since 0 -> 1 -> 2 -> 3 takes 3 flights
```

The in-place version reaches city 3 for 3 after one round, a trip of three flights where at most
two are allowed.

## The solution

```solution
```

**Why it works.** By induction on the round: before round `t + 1`, `cost` holds the cheapest
prices with at most `t` flights. A cheapest trip to `b` with at most `t + 1` flights either has at
most `t` flights, so its price is already `cost[b]` (kept by the copy), or ends with a flight
`a → b` after a cheapest trip to `a` with at most `t` flights, which the loop tries. Reading only
from `cost` and writing only to `new_cost` keeps the two rows apart.

What to watch for:

- **`k + 1` rounds, not `k`.** Stops are cities between flights.
- **The early exit.** If a round changes nothing, the next one would read the same row and change
  nothing either, so there is no point continuing. It's an easy win when `k` is large.
- **Unreached cities in Java and C++.** `INT_MAX + price` overflows to a negative number that
  looks very cheap. Skip cities still at infinity, or use a large finite value such as `10^9`.

## Another way: Dijkstra with the flight count

Dijkstra works if a city may be visited more than once: pop states `(price, city, flights used)`
from a heap in price order, and skip a state only when the city was already popped with **as few
or fewer** flights. That earlier pop was cheaper (the heap gives prices in order) and used no more
flights, so this state can't do better.

```python
import heapq
import math


def find_cheapest_price(n, flights, src, dst, k):
    out = [[] for _ in range(n)]
    for frm, to, price in flights:
        out[frm].append((to, price))
    fewest = [math.inf] * n  # fewest flights with which each city has been popped
    heap = [(0, src, 0)]  # (price so far, city, flights used)
    while heap:
        cost, city, used = heapq.heappop(heap)
        if city == dst:
            return cost  # the first time dst comes off the heap is the cheapest
        if used >= fewest[city] or used == k + 1:
            continue
        fewest[city] = used
        for nxt, price in out[city]:
            heapq.heappush(heap, (cost + price, nxt, used + 1))
    return -1
```

It often finishes sooner, because it stops as soon as `dst` comes off the heap, but it is longer
and its bound is looser. A [BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths)
that processes one flight per level and only re-queues a city when its price improves is the
Bellman-Ford rounds again, restricted to the cities reached so far.

## Complexity

With E flights:

- **Time: O(k · E).** At most `k + 1` rounds, each one pass over the flights, and the copy and
  comparison cost O(n) per round. At the largest sizes that is about 100 × 5,000 = 500,000
  relaxations, against millions or billions of trips for the search.
- **Space: O(n)** for the two rows of prices.

## Pitfalls and variations

- **Dijkstra that settles each city once** answers 3 (ignoring the stops) or `-1` (counting
  them) for the diagram above, instead of 6. Settling a city at its cheapest price is only safe
  when the number of flights doesn't matter.
- **Updating in place** lets a round take several flights, and answers 3 instead of 100 above.
- **Returning infinity** instead of `-1` when `dst` was never reached.
- **Follow-up: exactly `k` stops.** Start each round from all infinities instead of a copy, so
  `cost` means "exactly `t` flights", and read the answer from the last row.
- **Follow-up: print the trip.** Keep a parent per city for every round (a table of size
  `(k + 2) × n`), then walk back from `dst` in the last row.
- **Follow-up: negative prices.** Bellman-Ford still works with the round limit (a negative loop
  can only be used as often as the flights allow), while Dijkstra doesn't.
- **Follow-up: no stop limit.** Use plain Dijkstra, O(E log n). If every flight cost the same, a
  BFS would do, as in
  [Shortest Path in Binary Matrix](#/algo/problem/a35_shortest_path_in_binary_matrix).

> **Interview tip.** When a shortest-path problem limits the number of edges, say that the state
> needs the edge count. Then choose between the rounds of Bellman-Ford (short, clearly correct) and
> Dijkstra over (city, count) states (more code, often faster in practice).
