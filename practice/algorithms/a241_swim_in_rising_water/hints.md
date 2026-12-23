**Hint 1.** At time `t`, you can stand on exactly the squares with elevation at most `t`, so you
can reach the corner at time `t` exactly when some route to it has no square higher than `t`. The
answer is the smallest possible "highest square on the route", over all routes.

**Hint 2.** If you can reach the corner at time `t`, you can at any later time too. That makes the
answer something you can [binary search](#/algo/learn/patterns/binary-search-on-the-answer): for a
candidate `t`, a BFS or DFS over the squares at most `t` says whether the corner is reachable.

**Hint 3.** Or adapt Dijkstra's algorithm. In
[Network Delay Time](#/algo/problem/a238_network_delay_time) a route costs the sum of its links;
here it costs its highest square. Keep a min-heap of `(earliest time to stand here, row, col)` and
always expand the cheapest square on the frontier. A neighbour's time is
`max(current time, its elevation)`.

**Hint 4.** The first time the corner comes out of the heap, its time is the answer. Because the
cost of entering a square depends only on that square, the first time a square is pushed is
already its best, so you can mark squares when you push them.
