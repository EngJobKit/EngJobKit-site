**Hint 1.** The message reaches each server as early as the fastest route allows, so the time a
server receives it is the length of its shortest path from `k`. The answer is the largest of those
`n` shortest distances, or -1 if some server has no path at all.

**Hint 2.** BFS finds shortest paths when every link costs the same. Here the costs differ, and the
route with fewer links can be slower (Example 1). Relaxing every link again and again until nothing
improves (Bellman-Ford) works, but can take `n` passes over all the links.

**Hint 3.** Process servers in the order in which the message reaches them. The server with the
smallest tentative arrival time among those not yet processed can't be reached any sooner, because
every other route passes through a server that is reached no earlier and the link times are never
negative.

**Hint 4.** That is [Dijkstra's algorithm](#/algo/learn/patterns/weighted-edges-dijkstra): a
min-heap of `(time, server)`. Pop the smallest; if it is worse than the best time already recorded
for that server, it is stale, so skip it; otherwise push `(time + w, v)` for every link whose
arrival beats `v`'s best so far.
