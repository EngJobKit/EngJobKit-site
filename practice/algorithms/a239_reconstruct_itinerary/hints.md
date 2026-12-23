**Hint 1.** Airports are nodes and tickets are directed edges (with repeats allowed). Using every
ticket exactly once is a walk that crosses every edge once: an *Eulerian path* starting at JFK. A
first attempt: from the current airport, always take the alphabetically smallest unused ticket.
Where does Example 3 break it?

**Hint 2.** Backtracking fixes the greedy walk (undo a ticket when the walk gets stuck with tickets
left) and, trying destinations in alphabetical order, the first complete trip it finds is the
answer. But a dead end can be discovered late, after many orderings of other tickets have been
tried. Can you avoid ever undoing a ticket?

**Hint 3.** When a greedy walk gets stuck, it is stuck at the airport where the whole trip must
end: every ticket out of it is used. So that airport goes **last**. Back up one airport and, if
it still has unused tickets, walk again from there; whatever that detour finds gets spliced in
before the end.

**Hint 4.** That is Hierholzer's algorithm as a post-order DFS: `visit(a)` repeatedly takes the
smallest unused ticket out of `a` and visits its destination; when `a` has none left, append `a`
to the route. The route comes out backwards: reverse it at the end. Sorting the tickets once and
popping the smallest destination makes each step O(1).
