**Hint 1.** The distance from a room to a gate, counted in steps through rooms, is a shortest path
in an unweighted graph whose nodes are the cells. Breadth-first search finds those. But searching
from every room, or from every gate separately, repeats a lot of work. How many searches would
that be on a floor with 300 gates?

**Hint 2.** A room only cares about its *nearest* gate, whichever one that is. Put all the gates
into the queue at the start, at distance 0, and run one breadth-first search from all of them
together.

**Hint 3.** That search hands out cells in order of distance from the nearest gate: every room one
step from some gate, then every room two steps away, and so on. So the first time it reaches a
room, it has found that room's final distance. Write it into the grid, and never touch that room
again.

**Hint 4.** The grid can be its own visited set: a room still holding `INF` has not been reached.
Set `rooms[nr][nc] = rooms[r][c] + 1` when you queue a neighbour. Rooms no gate can reach are
never queued and keep their `INF`. One pass, O(m · n).
